from abc import ABC, abstractmethod
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock
from typing import Optional
import uuid

import cv2
import numpy as np


class CameraInterface(ABC):
    camera_id: str

    @abstractmethod
    def connect(self) -> bool: ...

    @abstractmethod
    def disconnect(self) -> None: ...

    @abstractmethod
    def capture(self) -> Optional[np.ndarray]: ...

    @abstractmethod
    def status(self) -> dict: ...


class OpenCVCamera(CameraInterface):
    def __init__(self, camera_id: str = "usb-camera-0", device_index: int = 0, width: int = 1280, height: int = 720):
        self.camera_id = camera_id
        self.device_index = device_index
        self.width = width
        self.height = height
        self.capture_device: Optional[cv2.VideoCapture] = None
        self.failures = 0
        self.last_acquisition: Optional[datetime] = None
        self._lock = Lock()

    def connect(self) -> bool:
        self.capture_device = cv2.VideoCapture(self.device_index)
        self.capture_device.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.capture_device.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        return self.capture_device.isOpened()

    def disconnect(self) -> None:
        if self.capture_device:
            self.capture_device.release()
        self.capture_device = None

    def capture(self) -> Optional[np.ndarray]:
        with self._lock:
            if not self.capture_device or not self.capture_device.isOpened():
                self.failures += 1
                return None
            ok, frame = self.capture_device.read()
            if not ok:
                self.failures += 1
                return None
            self.last_acquisition = datetime.now(timezone.utc)
            return frame

    def status(self) -> dict:
        connected = bool(self.capture_device and self.capture_device.isOpened())
        return {
            "camera_id": self.camera_id,
            "connected": connected,
            "simulated": False,
            "last_acquisition": self.last_acquisition,
            "acquisition_failures": self.failures,
            "resolution": (self.width, self.height),
        }


class SimulatedCamera(CameraInterface):
    def __init__(self, camera_id: str = "simulated-camera-01", width: int = 1280, height: int = 720):
        self.camera_id = camera_id
        self.width = width
        self.height = height
        self.connected = False
        self.failures = 0
        self.last_acquisition: Optional[datetime] = None

    def connect(self) -> bool:
        self.connected = True
        return True

    def disconnect(self) -> None:
        self.connected = False

    def capture(self) -> Optional[np.ndarray]:
        if not self.connected:
            self.failures += 1
            return None
        h, w = self.height, self.width
        rng = np.random.default_rng()
        frame = rng.integers(150, 230, (h, w, 3), dtype=np.uint8)
        cv2.rectangle(frame, (int(w * .3), int(h * .25)), (int(w * .72), int(h * .78)), (80, 100, 120), -1)
        cv2.rectangle(frame, (int(w * .34), int(h * .48)), (int(w * .68), int(h * .54)), (220, 220, 220), -1)
        cv2.putText(frame, "PRD-10245  /  SN-009821", (int(w * .36), int(h * .52)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (30, 30, 30), 2)
        self.last_acquisition = datetime.now(timezone.utc)
        return frame

    def status(self) -> dict:
        return {
            "camera_id": self.camera_id,
            "connected": self.connected,
            "simulated": True,
            "last_acquisition": self.last_acquisition,
            "acquisition_failures": self.failures,
            "resolution": (self.width, self.height),
        }


class IndustrialCameraAdapter(CameraInterface):
    """No-SDK placeholder for Zebra/Matrox; requires vendor SDK and hardware."""

    def __init__(self, camera_id: str, vendor: str):
        self.camera_id = camera_id
        self.vendor = vendor
        self.connected = False

    def connect(self) -> bool:
        raise NotImplementedError(
            f"{self.vendor} SDK integration is not configured. Implement vendor SDK calls in this adapter."
        )

    def disconnect(self) -> None:
        self.connected = False

    def capture(self) -> Optional[np.ndarray]:
        raise NotImplementedError("Vendor SDK capture is not configured.")

    def status(self) -> dict:
        return {
            "camera_id": self.camera_id,
            "connected": False,
            "simulated": False,
            "last_acquisition": None,
            "acquisition_failures": 0,
            "resolution": (0, 0),
        }
