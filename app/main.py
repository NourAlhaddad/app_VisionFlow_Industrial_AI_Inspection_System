from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

import cv2
import numpy as np
from fastapi import Depends, FastAPI, File, HTTPException, Query, UploadFile
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.ai import OllamaVisionProvider
from app.camera import OpenCVCamera, SimulatedCamera
from app.config import get_settings
from app.cv import MockDetectionProvider
from app.db import get_db, init_db
from app.inspection import InspectionEngine
from app.integrations import ExternalAPIClient
from app.models import Inspection
from app.schemas import InspectionCreate, InspectionResponse

settings = get_settings()
init_db()

app = FastAPI(
    title="VisionFlow Industrial Inspection API",
    version="1.0.0",
    description="Traceable industrial visual inspection and device monitoring API.",
)

camera = SimulatedCamera(width=settings.camera_width, height=settings.camera_height)
camera.connect()
engine = InspectionEngine(
    settings.storage_dir,
    MockDetectionProvider(),
    OllamaVisionProvider(settings.ollama_url, settings.ollama_model),
)
external_client = ExternalAPIClient(settings.external_api_url, settings.external_api_key)


@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "service": "VisionFlow",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/api/devices")
def devices():
    return [camera.status()]


@app.get("/api/metrics")
def metrics(db: Session = Depends(get_db)):
    total = db.scalar(select(func.count()).select_from(Inspection)) or 0
    passed = db.scalar(select(func.count()).select_from(Inspection).where(Inspection.outcome == "PASS")) or 0
    failed = db.scalar(select(func.count()).select_from(Inspection).where(Inspection.outcome == "FAIL")) or 0
    review = db.scalar(select(func.count()).select_from(Inspection).where(Inspection.outcome == "REVIEW_REQUIRED")) or 0
    return {"total": total, "pass": passed, "fail": failed, "review_required": review}


@app.post("/api/image/upload")
async def upload_image(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()
    data = np.frombuffer(content, dtype=np.uint8)
    image = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if image is None:
        raise HTTPException(status_code=400, detail="Invalid or unsupported image file")
    result = engine.run(image, "upload")
    record = Inspection(**result)
    db.add(record)
    db.commit()
    db.refresh(record)
    return InspectionResponse.model_validate(record)


@app.post("/api/inspection", response_model=InspectionResponse)
async def create_inspection(payload: InspectionCreate, db: Session = Depends(get_db)):
    if payload.camera_id == "upload":
        raise HTTPException(status_code=400, detail="Use /api/image/upload for uploaded images")
    image = camera.capture()
    if image is None:
        raise HTTPException(status_code=503, detail="Camera is unavailable or capture failed")
    rules = payload.rules
    if payload.expected_product_id:
        rules["expected_product_id"] = payload.expected_product_id
    if payload.expected_batch_number:
        rules["expected_batch_number"] = payload.expected_batch_number
    result = engine.run(image, payload.camera_id, rules, settings.detection_confidence)
    record = Inspection(**result)
    db.add(record)
    db.commit()
    db.refresh(record)

    submitted, status = external_client.submit(result)
    record.api_submission_status = status if submitted or status == "not_configured" else status
    db.commit()
    return InspectionResponse.model_validate(record)


@app.get("/api/inspection", response_model=list[InspectionResponse])
def list_inspections(
    limit: int = Query(default=50, ge=1, le=500),
    outcome: Optional[str] = None,
    db: Session = Depends(get_db),
):
    statement = select(Inspection).order_by(Inspection.timestamp.desc()).limit(limit)
    if outcome:
        statement = statement.where(Inspection.outcome == outcome.upper())
    return [InspectionResponse.model_validate(row) for row in db.scalars(statement)]


@app.get("/api/inspection/{inspection_id}", response_model=InspectionResponse)
def get_inspection(inspection_id: int, db: Session = Depends(get_db)):
    row = db.get(Inspection, inspection_id)
    if not row:
        raise HTTPException(status_code=404, detail="Inspection not found")
    return InspectionResponse.model_validate(row)
