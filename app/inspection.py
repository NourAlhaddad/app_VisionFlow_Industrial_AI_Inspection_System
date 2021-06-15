import uuid
from pathlib import Path
from typing import Optional

import cv2
import numpy as np

from app.ai import AIProvider
from app.cv import DetectionProvider, draw_detections, preprocess_image, validate_image_quality
from app.ocr import detect_barcodes, extract_ocr
from app.rules import evaluate_rules


class InspectionEngine:
    def __init__(
        self,
        storage_dir: Path,
        detector: DetectionProvider,
        ai_provider: AIProvider,
    ):
        self.storage_dir = storage_dir
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        self.detector = detector
        self.ai_provider = ai_provider

    def run(
        self,
        image: np.ndarray,
        camera_id: str = "demo-camera",
        rules: dict | None = None,
        confidence: float = 0.25,
    ) -> dict:
        external_id = uuid.uuid4().hex
        original_path = self.storage_dir / f"{external_id}_original.jpg"
        cv2.imwrite(str(original_path), image)

        try:
            processed = preprocess_image(image)
            quality = validate_image_quality(processed)
            detections = self.detector.detect(processed, confidence)
            ocr = extract_ocr(processed)
            barcodes = detect_barcodes(processed)
            outcome, reasons = evaluate_rules(detections, ocr, barcodes, quality, rules)
            processed_image = draw_detections(processed, detections)
            processed_path = self.storage_dir / f"{external_id}_processed.jpg"
            cv2.imwrite(str(processed_path), processed_image)

            context = {
                "quality": quality,
                "detections": [
                    {"label": d.label, "confidence": d.confidence, "box": d.box}
                    for d in detections
                ],
                "ocr": ocr,
                "barcodes": barcodes,
                "deterministic_outcome": outcome,
                "deterministic_reasons": reasons,
            }
            ai_description = self.ai_provider.describe(str(processed_path), context)

            return {
                "external_id": external_id,
                "camera_id": camera_id,
                "original_image_path": str(original_path),
                "processed_image_path": str(processed_path),
                "detection_results": {"objects": [
                    {"label": d.label, "confidence": d.confidence, "box": d.box}
                    for d in detections
                ], "quality": quality},
                "ocr_results": ocr,
                "barcode_results": barcodes,
                "ai_description": ai_description,
                "outcome": outcome,
                "api_submission_status": "not_submitted",
                "error_log": None if not reasons else "; ".join(reasons),
            }
        except Exception as exc:
            return {
                "external_id": external_id,
                "camera_id": camera_id,
                "original_image_path": str(original_path),
                "processed_image_path": None,
                "detection_results": {},
                "ocr_results": {},
                "barcode_results": [],
                "ai_description": None,
                "outcome": "REVIEW_REQUIRED",
                "api_submission_status": "not_submitted",
                "error_log": f"{type(exc).__name__}: {exc}",
            }
