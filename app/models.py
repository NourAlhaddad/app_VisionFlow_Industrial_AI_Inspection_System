from datetime import datetime, timezone
from enum import Enum
from typing import Optional

from sqlalchemy import JSON, DateTime, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class InspectionOutcome(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"


class Inspection(Base):
    __tablename__ = "inspections"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    external_id: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), index=True
    )
    original_image_path: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)
    processed_image_path: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)
    camera_id: Mapped[str] = mapped_column(String(128), default="demo-camera")
    detection_results: Mapped[dict] = mapped_column(JSON, default=dict)
    ocr_results: Mapped[dict] = mapped_column(JSON, default=dict)
    barcode_results: Mapped[list] = mapped_column(JSON, default=list)
    ai_description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    outcome: Mapped[str] = mapped_column(String(32), default=InspectionOutcome.REVIEW_REQUIRED.value)
    api_submission_status: Mapped[str] = mapped_column(String(32), default="not_submitted")
    error_log: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
