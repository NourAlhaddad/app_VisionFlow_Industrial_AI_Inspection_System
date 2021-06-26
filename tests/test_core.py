import numpy as np
import pytest

from app.camera import SimulatedCamera
from app.cv import MockDetectionProvider, preprocess_image, validate_image_quality
from app.inspection import InspectionEngine
from app.rules import evaluate_rules


class FakeAI:
    def describe(self, image_path, context):
        return "Synthetic visible product description."


def test_simulated_camera_connect_capture_and_disconnect():
    camera = SimulatedCamera()
    assert camera.connect()
    image = camera.capture()
    assert image is not None
    assert camera.status()["simulated"] is True
    camera.disconnect()
    assert camera.status()["connected"] is False


def test_preprocess_and_quality():
    image = np.full((240, 320, 3), 160, dtype=np.uint8)
    processed = preprocess_image(image)
    quality = validate_image_quality(processed)
    assert processed.shape[1] == 320
    assert "quality_ok" in quality


def test_mock_detection_provider():
    detections = MockDetectionProvider().detect(np.zeros((200, 300, 3), dtype=np.uint8))
    assert detections
    assert detections[0].confidence >= 0.0


def test_deterministic_rules_fail_missing_label():
    outcome, reasons = evaluate_rules([], {"product_id": None, "text": ""}, [], {"quality_ok": True})
    assert outcome == "FAIL"
    assert reasons


def test_inspection_engine_creates_trace(tmp_path):
    engine = InspectionEngine(tmp_path, MockDetectionProvider(), FakeAI())
    image = np.full((240, 320, 3), 180, dtype=np.uint8)
    result = engine.run(image, "test-camera")
    assert result["external_id"]
    assert result["outcome"] in {"PASS", "FAIL", "REVIEW_REQUIRED"}
    assert result["original_image_path"]
