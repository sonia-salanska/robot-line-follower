import time

import numpy as np
from picamera2 import Picamera2

from src.config.hardware_config import CameraConfig
from src.hardware.base_camera import BaseCamera
from src.helpers.execution import execute_actions


class PiCamera(BaseCamera):
    def __init__(self, config: CameraConfig) -> None:
        self._width = config.width
        self._height = config.height

        self._is_running = False
        self._release_attempted = False

        self._picam2 = Picamera2()

        try:
            camera_config = self._picam2.create_video_configuration(
                main={
                    "size": (self._width, self._height),
                    "format": "RGB888",
                }
            )

            self._picam2.configure(camera_config)

        except Exception as init_error:
            try:
                self._picam2.close()

            except Exception as cleanup_error:
                init_error.add_note(
                    "Failed to close camera after "
                    f"initialization failure: {repr(cleanup_error)}"
                )

            raise

    @property
    def width(self) -> int:
        return self._width

    @property
    def height(self) -> int:
        return self._height

    def start(self) -> None:
        self._ensure_not_released()

        if self._is_running:
            return

        self._picam2.start()
        self._is_running = True

        time.sleep(0.5)

    def stop(self) -> None:
        if self._release_attempted or not self._is_running:
            return

        self._picam2.stop()
        self._is_running = False

    def read_frame(self) -> np.ndarray | None:
        self._ensure_not_released()
        self._ensure_running()

        return self._picam2.capture_array()

    def release(self) -> None:
        if self._release_attempted:
            return

        try:
            execute_actions(
                self.stop,
                self._close,
                error_message="Failed to release camera resources.",
            )

        finally:
            self._release_attempted = True

    def _close(self) -> None:
        self._picam2.close()
        self._is_running = False

    def _ensure_running(self) -> None:
        if not self._is_running:
            raise RuntimeError("Camera is not running.")

    def _ensure_not_released(self) -> None:
        if self._release_attempted:
            raise RuntimeError(
                "Camera release has been attempted."
            )
