# VisionFlow

VisionFlow is a production-oriented local demo for industrial AI visual inspection and traceability.

## Features

- FastAPI REST API with OpenAPI/Swagger
- Streamlit industrial dashboard
- Simulated and OpenCV USB camera adapters
- Image preprocessing and deterministic mock detection provider
- OCR/barcode hooks with OpenCV QR detection
- Ollama vision-provider interface
- Deterministic, configurable pass/fail/review rule engine
- SQLite persistence and PostgreSQL-compatible SQLAlchemy models
- Docker Compose and GitHub Actions

## Quick start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
copy .env.example .env
uvicorn app.main:app --reload
```

In another terminal:

```powershell
streamlit run dashboard.py
```

- API: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Dashboard: http://localhost:8501

## Docker

```powershell
docker compose up --build
```

## Demo behavior

The default demo camera creates a synthetic industrial product frame. The mock detection provider provides deterministic bounding boxes; it is not a trained defect detector. Add a real YOLO model by implementing `DetectionProvider`. AI decisions are advisory; pass/fail is always determined by `app/rules.py`.

## Hardware integration

`CameraInterface` is the supported abstraction. `IndustrialCameraAdapter` documents the vendor-SDK boundary but does not claim Zebra or Matrox support. When official SDKs and hardware are available, implement vendor connection, capture, disconnect, device enumeration, and status methods.

## API

- `POST /api/inspection`
- `GET /api/inspection`
- `GET /api/inspection/{id}`
- `POST /api/image/upload`
- `GET /api/devices`
- `GET /api/health`
- `GET /api/metrics`

## Testing

```powershell
pytest -q
```

## Generate synthetic samples

```powershell
python create_samples.py
```

The generated PNG files are synthetic demonstration assets and contain no third-party content.
