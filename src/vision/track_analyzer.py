import numpy as np

from src.config.vision_config import TrackAnalysisConfig
from src.vision.base_track_analyzer import BaseTrackAnalyzer


class TrackAnalyzer(BaseTrackAnalyzer):
    def __init__(self, config: TrackAnalysisConfig) -> None:
        self._config = config

    def analyze(self, mask: np.ndarray | None) -> float | None:
        if mask is None:
            return None

        self._validate_mask(mask)

        if mask.size == 0:
            return None

        column_pixel_sums = np.sum(mask, axis=0)
        total_line_pixels = int(np.sum(column_pixel_sums))

        if total_line_pixels < self._config.min_line_pixels:
            return None

        column_indices = np.arange(mask.shape[1])

        line_center_x = (
            np.sum(column_indices * column_pixel_sums)
            / total_line_pixels
        )

        screen_center_x = mask.shape[1] / 2.0

        raw_error = line_center_x - screen_center_x
        normalized_error = raw_error / screen_center_x

        return float(normalized_error)

    @staticmethod
    def _validate_mask(mask: np.ndarray) -> None:
        if not isinstance(mask, np.ndarray):
            raise TypeError("Mask must be a NumPy array.")

        if mask.ndim != 2:
            raise ValueError(
                "Expected a 2D binary mask."
            )

        if mask.dtype != np.bool_:
            raise ValueError(
                "Expected a binary mask with bool data type."
            )
