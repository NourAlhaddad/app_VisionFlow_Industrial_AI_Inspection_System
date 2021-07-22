# Troubleshooting

## API will not start

- Confirm dependencies: `pip install -e .`
- Ensure port 8000 is free.
- Inspect logs for database or storage permissions.

## Camera unavailable

- Verify camera index with a device tool.
- Ensure no other application holds the camera.
- Use demo mode when hardware is unavailable.

## No OCR output

Install Tesseract separately and add it to `PATH`, or implement PaddleOCR/EasyOCR in `app/ocr.py`.

## Ollama unavailable

Set `VISIONFLOW_OLLAMA_URL` and `VISIONFLOW_OLLAMA_MODEL`. Without Ollama, the provider returns an explicit unavailable message and rule-based inspection continues.
