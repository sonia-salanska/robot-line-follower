from dataclasses import dataclass

from src.config.validators import (
    validate_number,
    validate_non_negative,
    validate_range,
    validate_less_than
)


@dataclass(frozen=True, slots=True)
class ControlConfig:
    base_speed: float
    deadband: float

    def __post_init__(self) -> None:
        validate_number("base_speed", self.base_speed)
        validate_number("deadband", self.deadband)

        validate_range("base_speed", self.base_speed, 0.0, 100.0)
        validate_range("deadband", self.deadband, 0.0, 1.0)


@dataclass(frozen=True, slots=True)
class PIDConfig:
    kp: float
    ki: float
    kd: float
    min_output: float
    max_output: float
    integral_limit: float

    def __post_init__(self) -> None:
        for name, value in (
            ("kp", self.kp),
            ("ki", self.ki),
            ("kd", self.kd),
            ("min_output", self.min_output),
            ("max_output", self.max_output),
            ("integral_limit", self.integral_limit),
        ):
            validate_number(name, value)

        validate_non_negative("kp", self.kp)
        validate_non_negative("ki", self.ki)
        validate_non_negative("kd", self.kd)
        validate_non_negative("integral_limit", self.integral_limit)

        validate_less_than(
            "min_output",
            self.min_output,
            "max_output",
            self.max_output,
        )