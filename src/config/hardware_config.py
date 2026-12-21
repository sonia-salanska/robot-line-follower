from dataclasses import dataclass

from src.config.validators import (
    validate_integer,
    validate_number,
    validate_positive,
    validate_range,
    validate_less_than
)


@dataclass(frozen=True, slots=True)
class MotorConfig:
    in1: int
    in2: int
    pwm: int
    pwm_frequency: int
    min_speed: float
    max_speed: float

    def __post_init__(self) -> None:
        for name, pin in (
            ("in1", self.in1),
            ("in2", self.in2),
            ("pwm", self.pwm),
        ):
            validate_integer(name, pin)
            validate_range(name, pin, 0, 27)

        if len({self.in1, self.in2, self.pwm}) != 3:
            raise ValueError("Motor GPIO pins must be unique.")

        validate_integer("pwm_frequency", self.pwm_frequency)
        validate_positive("pwm_frequency", self.pwm_frequency)

        validate_number("min_speed", self.min_speed)
        validate_number("max_speed", self.max_speed)

        validate_range("min_speed", self.min_speed, -100, 100)
        validate_range("max_speed", self.max_speed, -100, 100)

        validate_less_than(
            "min_speed",
            self.min_speed,
            "max_speed",
            self.max_speed,
        )


@dataclass(frozen=True, slots=True)
class CameraConfig:
    width: int
    height: int

    def __post_init__(self) -> None:
        validate_integer("width", self.width)
        validate_integer("height", self.height)

        validate_less_than("zero", 0, "width", self.width)
        validate_less_than("zero", 0, "height", self.height)


@dataclass(frozen=True, slots=True)
class HardwareConfig:
    left_motor: MotorConfig
    right_motor: MotorConfig
    camera: CameraConfig

    def __post_init__(self) -> None:
        left_pins = {
            self.left_motor.in1,
            self.left_motor.in2,
            self.left_motor.pwm,
        }

        right_pins = {
            self.right_motor.in1,
            self.right_motor.in2,
            self.right_motor.pwm,
        }

        if left_pins & right_pins:
            raise ValueError("Motor GPIO pins must not overlap.")
