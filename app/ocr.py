import re
from typing import Optional

import cv2
import numpy as np


def detect_barcodes(image: np.ndarray) -> list[dict]:
    detector = cv2.barcode_BarcodeDetector() if hasattr(cv2, "barcode_BarcodeDetector") else None
    if detector is not None:
        ok, decoded_info, decoded_type, _ = detector.detectAndDecode(image)
        if ok:
            return [
                {"value": value, "type": kind}
                for value, kind in zip(decoded_info, decoded_type)
                if value
            ]
    qr = cv2.QRCodeDetector()
    value, points, _ = qr.detectAndDecode(image)
    return [{"value": value, "type": "QR_CODE"}] if value else []


def extract_ocr(image: np.ndarray) -> dict:
    """OpenCV-based OCR fallback. PaddleOCR/EasyOCR/Tesseract can replace this provider."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    text = ""
    try:
        import pytesseract

        text = pytesseract.image_to_string(gray)
    except (ImportError, Exception):
        pass

    lines = [line.strip() for line in text.splitlines() if line.strip()]
    product = re.search(r"\b(?:PRD|PDT)[-_]?[A-Z0-9]+\b", text, re.I)
    batch = re.search(r"\b(?:[A-Z]{2,}\s*[-/]?\s*202\d|202\d[-/][A-Z])[-A-Z0-9]*\b", text, re.I)
    serial = re.search(r"\b(?:SN|SER)[-_]?[A-Z0-9]+\b", text, re.I)
    return {
        "text": text,
        "lines": lines,
        "product_id": product.group(0).upper().replace(" ", "") if product else None,
        "batch_number": batch.group(0).upper().replace(" ", "") if batch else None,
        "serial_number": serial.group(0).upper().replace(" ", "") if serial else None,
        "ocr_confidence": 0.0 if not text else 0.75,
    }
