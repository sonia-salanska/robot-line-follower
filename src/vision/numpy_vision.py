import numpy as np

from src.config.vision_config import VisionConfig
from src.vision.base_vision import BaseVision


class NumPyVision(BaseVision):
    def __init__(self, config: VisionConfig) -> None:
        self._config = config

    def process(
        self,
        frame: np.ndarray | None,
    ) -> np.ndarray | None:
        if frame is None:
            return None

        self._validate_frame(frame)

        if frame.size == 0:
            return None

        height, width = frame.shape[:2]

        top = int(height * self._config.roi_top_ratio)
        bottom = int(height * self._config.roi_bottom_ratio)

        x_margin = int(width * self._config.roi_x_margin_ratio)

        region_of_interest = frame[
            top:bottom,
            x_margin:width - x_margin,
        ]

        if region_of_interest.size == 0:
            return None

        green_channel = region_of_interest[:, :, 1]

        binary_line_mask = (
            green_channel < self._config.threshold_value
        )

        return binary_line_mask

    @staticmethod
    def _validate_frame(frame: np.ndarray) -> None:
        if not isinstance(frame, np.ndarray):
            raise TypeError("Frame must be a NumPy array.")

        if frame.ndim != 3 or frame.shape[2] != 3:
            raise ValueError(
                "Expected an RGB image with 3 channels."
            )

        if frame.dtype != np.uint8:
            raise ValueError(
                "Expected an RGB image with uint8 data type."
            )