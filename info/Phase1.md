Project: VisionFlow – Industrial AI Visual Inspection & Traceability Platform

Act as a Senior Software Engineer, Machine Vision Engineer, Industrial Automation Engineer, and AI Integration Architect.

Your task is to design and build a complete, production-oriented portfolio application called VisionFlow.

The application should simulate a real industrial machine vision inspection system used in manufacturing environments, combining industrial camera acquisition, computer vision, barcode recognition, OCR, AI-powered image analysis, hardware connectivity monitoring, and REST API integration.

The final result must be a working application that can be demonstrated locally and published on GitHub.

1. Project objectives

Build an industrial visual inspection platform capable of:

Capturing images from webcams, USB cameras, and uploaded image files.
Supporting an extensible camera interface for future Zebra/Matrox industrial camera integration.
Detecting objects and potential defects using computer vision.
Reading product labels, serial numbers, batch numbers, and barcodes.
Extracting text from scanned documents and product images.
Using AI models to generate visual descriptions and inspection summaries.
Sending structured inspection results through REST APIs.
Monitoring camera connectivity and device health.
Maintaining an inspection history and traceability records.

The application should resemble a real industrial inspection solution rather than a generic AI chatbot.

2. Technology stack

Use the following technologies:

Backend and programming

Python 3.11+
FastAPI
Pydantic
SQLAlchemy
SQLite initially, with PostgreSQL compatibility.

Computer vision

OpenCV
Ultralytics YOLO
Pillow
CVAT-compatible annotation formats.

OCR and barcode recognition

PaddleOCR or EasyOCR
Tesseract as an optional OCR engine.
ZXing or ZBar for barcode and QR code recognition.

AI integration

Ollama for local AI inference.
A vision-language model for image descriptions.
Design the AI interface to support additional providers later.

Frontend

Streamlit for the initial dashboard.
Professional industrial-style UI.
Clear inspection results, status indicators, image previews, and device monitoring.

Testing and deployment

Pytest
Docker
Docker Compose
GitHub Actions.
3. Main application modules
A. Camera and image acquisition

Create a camera management module that supports:

Webcam capture using OpenCV.
USB camera integration where supported.
Image upload.
Camera connection and disconnection detection.
Device status monitoring.
Image capture timestamps.
Configurable resolution and frame rate.
Saving original and processed images.

Create an abstract camera interface so that proprietary industrial camera SDKs can be integrated later.

Do not pretend to support Matrox or Zebra hardware without the actual SDK and hardware. Provide a clearly documented integration adapter interface.

B. Computer vision and object detection

Implement:

YOLO-based object detection.
Bounding boxes and confidence scores.
Object classification.
Image preprocessing using OpenCV.
Image resizing and normalization.
Detection result visualization.
Configurable detection thresholds.

Use pretrained models initially. Allow users to configure their own models later.

C. OCR and barcode recognition

Implement:

OCR text extraction from product images.
Barcode and QR code detection.
Extraction of serial numbers and batch identifiers.
Detection of missing or unreadable labels.
Structured extraction of recognized information.

Return results in structured JSON.

Example:

{ "product_id": "PRD-10245", "batch_number": "2026-A", "serial_number": "SN-009821", "barcode": "PRD-10245", "ocr_confidence": 0.96 }

D. AI visual inspection

Integrate Ollama with a compatible vision-language model.

The AI module should:

Analyze captured product images.
Generate visual descriptions.
Identify potential visible defects.
Summarize OCR and object detection findings.
Produce structured inspection reports.
Clearly distinguish AI-generated observations from verified inspection rules.

Never allow an AI-generated description alone to determine whether a product passes quality inspection. Use configurable deterministic validation rules for pass/fail decisions.

E. Inspection engine

Create a central inspection pipeline:

Capture or upload image.
Validate image quality.
Preprocess image.
Run object detection.
Run OCR.
Read barcode or QR code.
Execute configurable inspection rules.
Generate an AI description.
Produce an inspection report.
Save results and images.
Submit results to an external REST API.

Support three inspection outcomes:

PASS
FAIL
REVIEW REQUIRED

Allow users to configure basic inspection rules.

F. REST API integration

Use FastAPI to expose endpoints.

Implement:

POST /api/inspection
GET /api/inspection
GET /api/inspection/{id}
POST /api/image/upload
GET /api/devices
GET /api/health
GET /api/metrics

Include:

Pydantic request and response models.
Input validation.
Error handling.
API logging.
Swagger/OpenAPI documentation.
Configurable external API integration.
G. Industrial device monitoring

Create a device management module that monitors:

Camera connection status.
Device identification.
Connection errors.
Last successful image acquisition.
Device availability.
Acquisition failures.

Include a simulated industrial camera mode so the application can demonstrate device connectivity without physical hardware.

H. Dashboard

Create a professional industrial dashboard with these sections:

Overview – Inspection counts, pass/fail rates, device health.
Live Inspection – Camera feed, capture, detection results.
Image Analysis – Object detection, OCR, barcode results.
AI Inspection – Generated descriptions and summaries.
Device Management – Camera connectivity and status.
Inspection History – Searchable inspection records.
API Integration – API status, request history, JSON payloads.
Configuration – Models, thresholds, camera settings.

Use a clean industrial design with dark navy, neutral grey, and subtle blue accents.

4. Database and traceability

Store:

Inspection ID.
Timestamp.
Original image path.
Processed image path.
Camera/device ID.
Detection results.
OCR results.
Barcode results.
AI description.
Inspection outcome.
API submission status.
Error and troubleshooting logs.

Ensure every inspection can be traced back to its original image and processing results.

5. Automated testing

Create a proper testing suite using Pytest.

Test:

Image acquisition.
Image preprocessing.
Object detection result handling.
OCR extraction.
Barcode recognition.
Inspection rules.
API endpoints.
Database persistence.
Camera disconnection handling.
Error handling.

Use mocked cameras and AI responses so the tests can run without physical hardware or an LLM.

6. Docker and CI/CD

Create:

Dockerfile.
docker-compose.yml.
requirements.txt or pyproject.toml.
GitHub Actions workflow.

The application should start locally with a simple command:

docker compose up --build

Provide environment configuration through .env.example.

Do not commit API keys, passwords, or private configuration.

7. Documentation and knowledge base

Create professional documentation:

README.md
Architecture diagram.
Installation guide.
Camera configuration guide.
Hardware integration guide.
OCR and barcode configuration.
AI model configuration.
REST API documentation.
Troubleshooting guide.
Example inspection workflows.

Also include a section explaining how to integrate actual Zebra/Matrox hardware using their official SDKs when available.

8. Sample data and demonstration

Provide sample images representing:

Normal manufactured products.
Products with visible defects.
Product labels.
Serial numbers.
Barcodes and QR codes.
Scanned documents.

Use legally reusable or synthetic sample images.

Include a demo mode that works without industrial hardware.

9. Engineering requirements

Follow these principles:

Clean architecture and separation of concerns.
Reusable Python modules.
Type hints.
Meaningful logging.
Error handling.
Configuration-driven behavior.
No hardcoded credentials.
Maintainable code.
Automated tests.
Clear documentation.

Avoid placing all application logic inside one Python file.

Do not create fake integrations or claim that hardware has been tested when it has not.

10. Development approach

Work incrementally.

First:

Inspect the project directory.
Propose the architecture.
Create the directory structure.
Define the database models and API contracts.

Then implement the application in milestones:

Milestone 1: Camera acquisition and image upload.

Milestone 2: OpenCV processing, YOLO object detection.

Milestone 3: OCR and barcode recognition.

Milestone 4: AI image descriptions using Ollama.

Milestone 5: Inspection engine and deterministic pass/fail rules.

Milestone 6: FastAPI integration and database persistence.

Milestone 7: Industrial dashboard and device monitoring.

Milestone 8: Automated tests, Docker, CI/CD, and documentation.

After every milestone:

Run the application.
Execute relevant tests.
Fix errors.
Update documentation.
Provide a summary of implemented features.

Do not stop after generating boilerplate files. Implement functional modules and verify them.

If a dependency or hardware SDK is unavailable, implement a working alternative or a documented adapter rather than blocking the project.

11. Final deliverables

The final repository must contain:

A working industrial visual inspection application.
Python backend and computer vision modules.
Camera acquisition and simulated device integration.
OCR and barcode recognition.
AI-powered visual descriptions.
REST API and Swagger documentation.
Industrial dashboard.
Inspection history and traceability.
Automated test suite.
Docker deployment.
GitHub Actions CI/CD.
Complete README and technical documentation.

The final goal is to demonstrate the capabilities of a Machine Vision Engineer, Industrial Software Engineer, Systems Integration Engineer, and Forward Deployed Engineer.

Start by proposing the architecture and implementing Milestone 1. Continue through the milestones without stopping for approval after each one. Ask questions only when a genuine technical decision cannot reasonably be made without clarification.