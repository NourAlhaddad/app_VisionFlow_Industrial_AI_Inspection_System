from dataclasses import dataclass
from typing import Optional

import cv2
import numpy as np


@dataclass
class Detection:
    label: str
    confidence: float
    box: tuple[int, int, int, int]


def preprocess_image(image: np.ndarray, width: int = 1280) -> np.ndarray:
    if image is None or image.size == 0:
        raise ValueError("Cannot preprocess an empty image")
    h, w = image.shape[:2]
    if w > width:
        image = cv2.resize(image, (width, max(1, int(h * width / w))), interpolation=cv2.INTER_AREA)
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    l = clahe.apply(l)
    return cv2.cvtColor(cv2.merge((l, a, b)), cv2.COLOR_LAB2BGR)


def validate_image_quality(image: np.ndarray) -> dict:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    laplacian = cv2.Laplacian(gray, cv2.CV_64F).var()
    mean_brightness = float(np.mean(gray))
    return {
        "sharpness": round(float(laplacian), 2),
        "brightness": round(mean_brightness, 2),
        "quality_ok": laplacian >= 100 and 30 <= mean_brightness <= 225,
    }


class DetectionProvider:
    def detect(self, image: np.ndarray, confidence: float = 0.25) -> list[Detection]:
        return []


class MockDetectionProvider(DetectionProvider):
    """Deterministic demo/fallback provider; replace with Ultralytics YOLO."""

    def detect(self, image: np.ndarray, confidence: float = 0.25) -> list[Detection]:
        h, w = image.shape[:2]
        if confidence > 0.9:
            return []
        return [
            Detection("manufactured-product", 0.94, (int(w * .28), int(h * .20), int(w * .74), int(h * .78))),
            Detection("product-label", 0.88, (int(w * .34), int(h * .48), int(w * .68), int(h * .54))),
        ]


def draw_detections(image: np.ndarray, detections: list[Detection]) -> np.ndarray:
    output = image.copy()
    for detection in detections:
        x1, y1, x2, y2 = detection.box
        cv2.rectangle(output, (x1, y1), (x2, y2), (68, 153, 255), 2)
        label = f"{detection.label} {detection.confidence:.2f}"
        cv2.putText(output, label, (x1, max(20, y1 - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (68, 153, 255), 2)
    return output
