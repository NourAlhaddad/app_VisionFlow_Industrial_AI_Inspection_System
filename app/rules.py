from typing import Any


def evaluate_rules(
    detections: list[Any],
    ocr: dict,
    barcodes: list[dict],
    quality: dict,
    rules: dict | None = None,
) -> tuple[str, list[str]]:
    rules = rules or {}
    reasons: list[str] = []

    if not quality.get("quality_ok"):
        reasons.append("Image quality check failed")
    if rules.get("require_product_label", True) and not (ocr.get("product_id") or ocr.get("text")):
        reasons.append("Required product label text was not detected")
    if rules.get("require_barcode", False) and not barcodes:
        reasons.append("Required barcode or QR code was not detected")
    if rules.get("require_detections", True) and not detections:
        reasons.append("No verified object detections")

    expected_product = rules.get("expected_product_id")
    if expected_product and ocr.get("product_id") and ocr["product_id"] != expected_product:
        reasons.append("Product ID mismatch")
    expected_batch = rules.get("expected_batch_number")
    if expected_batch and ocr.get("batch_number") and ocr["batch_number"] != expected_batch:
        reasons.append("Batch number mismatch")

    if reasons:
        return "FAIL", reasons
    if quality.get("sharpness", 0) < 100:
        return "REVIEW_REQUIRED", ["Low image sharpness requires operator review"]
    return "PASS", []
