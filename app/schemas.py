from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field


class CameraStatus(BaseModel):
    camera_id: str
    connected: bool
    simulated: bool = False
    last_acquisition: Optional[datetime] = None
    acquisition_failures: int = 0
    resolution: tuple[int, int]


class DetectionObject(BaseModel):
    label: str
    confidence: float = Field(ge=0.0, le=1.0)
    box: tuple[int, int, int, int]


class InspectionCreate(BaseModel):
    camera_id: str = "demo-camera"
    expected_product_id: Optional[str] = None
    expected_batch_number: Optional[str] = None
    rules: dict[str, Any] = Field(default_factory=dict)


class InspectionResponse(BaseModel):
    id: int
    external_id: str
    timestamp: datetime
    original_image_path: Optional[str]
    processed_image_path: Optional[str]
    camera_id: str
    detection_results: dict
    ocr_results: dict
    barcode_results: list
    ai_description: Optional[str]
    outcome: str
    api_submission_status: str

    model_config = {"from_attributes": True}


class InspectionReport(BaseModel):
    external_id: str
    timestamp: datetime
    outcome: str
    detections: list[DetectionObject]
    ocr: dict[str, Any]
    barcodes: list[dict[str, Any]]
    ai_description: Optional[str]
