from dataclasses import dataclass

from src.config.validators import (
    validate_integer,
    validate_number,
    validate_positive,
    validate_range,
    validate_less_than
)



@dataclass(frozen=True, slots=True)
class VisionConfig:
    threshold_value: int
    roi_top_ratio: float
    roi_bottom_ratio: float
    roi_x_margin_ratio: float

    def __post_init__(self) -> None:
        validate_integer("threshold_value", self.threshold_value)
        validate_range("threshold_value", self.threshold_value, 0, 255)

        validate_number("roi_top_ratio", self.roi_top_ratio)
        validate_number("roi_bottom_ratio", self.roi_bottom_ratio)
        validate_number("roi_x_margin_ratio", self.roi_x_margin_ratio)

        validate_range("roi_top_ratio", self.roi_top_ratio, 0.0, 1.0)
        validate_range("roi_bottom_ratio", self.roi_bottom_ratio, 0.0, 1.0)
        validate_range("roi_x_margin_ratio", self.roi_x_margin_ratio, 0.0, 0.5)

        validate_less_than(
            "roi_top_ratio", self.roi_top_ratio,
            "roi_bottom_ratio", self.roi_bottom_ratio,
        )


@dataclass(frozen=True, slots=True)
class TrackAnalysisConfig:
    min_line_pixels: int

    def __post_init__(self) -> None:
        validate_integer("min_line_pixels", self.min_line_pixels)
        validate_positive("min_line_pixels", self.min_line_pixels)