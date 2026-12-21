import math

import RPi.GPIO as GPIO

from src.config.hardware_config import MotorConfig
from src.hardware.base_motor import BaseMotor


class DCMotor(BaseMotor):
    def __init__(self, config: MotorConfig) -> None:
        self._config = config
        self._current_speed = 0.0
        self._release_attempted = False
        self._pwm = None

        try:
            GPIO.setmode(GPIO.BCM)

            GPIO.setup(config.in1, GPIO.OUT, initial=GPIO.LOW)
            GPIO.setup(config.in2, GPIO.OUT, initial=GPIO.LOW)
            GPIO.setup(config.pwm, GPIO.OUT, initial=GPIO.LOW)

            self._pwm = GPIO.PWM(
                config.pwm,
                config.pwm_frequency,
            )
            self._pwm.start(0)

        except Exception as init_error:
            try:
                self._cleanup()
            except Exception as cleanup_error:
                init_error.add_note(
                    f"Additional error during initialization cleanup: "
                    f"{repr(cleanup_error)}"
                )

            raise

    @property
    def current_speed(self) -> float:
        return self._current_speed

    @property
    def is_running(self) -> bool:
        return self._current_speed != 0.0

    def set_speed(self, speed: float) -> None:
        self._ensure_not_released()
        self._validate_speed(speed)

        speed = max(
            self._config.min_speed,
            min(self._config.max_speed, speed),
        )

        if speed > 0:
            GPIO.output(self._config.in1, GPIO.HIGH)
            GPIO.output(self._config.in2, GPIO.LOW)
        elif speed < 0:
            GPIO.output(self._config.in1, GPIO.LOW)
            GPIO.output(self._config.in2, GPIO.HIGH)
        else:
            GPIO.output(self._config.in1, GPIO.LOW)
            GPIO.output(self._config.in2, GPIO.LOW)

        self._pwm.ChangeDutyCycle(abs(speed))
        self._current_speed = speed

    def stop(self) -> None:
        self.set_speed(0.0)

    def release(self) -> None:
        errors: list[Exception] = []

        try:
            self.stop()
        except Exception as error:
            errors.append(error)

        try:
            self._cleanup()
        except Exception as error:
            errors.append(error)

        finally:
            self._release_attempted = True

        if errors:
            raise ExceptionGroup(
                "Failed to release motor.",
                errors
            )

    def _cleanup(self) -> None:
        pwm = self._pwm
        self._pwm = None

        errors: list[Exception] = []

        if pwm is not None:
            try:
                pwm.stop()
            except Exception as error:
                errors.append(error)

        try:
            GPIO.cleanup([
                self._config.in1,
                self._config.in2,
                self._config.pwm
            ])
        except Exception as error:
            errors.append(error)

        if errors:
            raise ExceptionGroup(
                "Failed to clean up motor GPIO resources.",
                errors
            )

    def _ensure_not_released(self) -> None:
            if self._release_attempted:
                raise RuntimeError("Motor release has been attempted.")

    @staticmethod
    def _validate_speed(speed: float) -> None:
        if isinstance(speed, bool) or not isinstance(speed, (int, float)):
            raise TypeError("Motor speed must be a number.")

        if isinstance(speed, float) and not math.isfinite(speed):
            raise ValueError("Motor speed must be finite.")