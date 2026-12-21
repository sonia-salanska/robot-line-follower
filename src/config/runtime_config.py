from dataclasses import dataclass

from src.config.validators import (
    validate_integer,
    validate_positive,
    validate_non_negative,
    validate_less_than
)


@dataclass(frozen=True, slots=True)
class RuntimeConfig:
    loop_interval: float
    max_dt: float
    line_loss_timeout: float
    max_lost_frames: int

    def __post_init__(self) -> None:
        validate_positive("loop_interval", self.loop_interval)
        validate_positive("max_dt", self.max_dt)
        validate_positive("line_loss_timeout", self.line_loss_timeout)

        validate_integer("max_lost_frames", self.max_lost_frames)
        validate_non_negative("max_lost_frames", self.max_lost_frames)

        validate_less_than(
            "loop_interval",
            self.loop_interval,
            "max_dt",
            self.max_dt,
        )