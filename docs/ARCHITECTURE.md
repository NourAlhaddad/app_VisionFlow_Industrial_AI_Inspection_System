# Architecture

```text
Camera/Upload -> InspectionEngine -> Preprocessing -> Detection
                                     -> OCR/Barcode
                                     -> Deterministic Rules -> Outcome
                                     -> Ollama AI Description
                                     -> SQLite Trace Record
                                     -> External API

FastAPI REST -> SQLAlchemy
Streamlit Dashboard -> REST API
```

Core boundaries:

- `app/camera.py`: acquisition adapters
- `app/cv.py`: preprocessing and detection boundary
- `app/ocr.py`: OCR/barcode boundaries
- `app/ai.py`: AI provider boundary
- `app/rules.py`: verified pass/fail decisions
- `app/inspection.py`: orchestration
- `app/models.py`: traceability persistence
- `app/main.py`: REST application
