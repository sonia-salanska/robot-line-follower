import math
from typing import Any

from src.config.control_config import PIDConfig


class PIDController:
    def __init__(self, config: PIDConfig) -> None:
        self._config = config
        self.reset()

    def update(self, error: float, dt: float) -> float:
        self._validate_input("error", error)
        self._validate_input("dt", dt, positive=True)

        proportional = self._config.kp * error

        derivative = 0.0

        if self._previous_error is not None:
            derivative = (
                (error - self._previous_error) / dt
            )

        candidate_integral = (
            self._integral + error * dt
        )

        candidate_integral = max(
            -self._config.integral_limit,
            min(
                self._config.integral_limit,
                candidate_integral,
            )
        )

        candidate_output = (
            proportional
            + self._config.ki * candidate_integral
            + self._config.kd * derivative
        )

        if (
            self._config.min_output
            <= candidate_output
            <= self._config.max_output
            or (
                candidate_output > self._config.max_output
                and error < 0
            )
            or (
                candidate_output < self._config.min_output
                and error > 0
            )
        ):
            self._integral = candidate_integral

        output = (
            proportional
            + self._config.ki * self._integral
            + self._config.kd * derivative
        )

        output = max(
            self._config.min_output,
            min(self._config.max_output, output)
        )

        self._previous_error = error

        return float(output)

    def reset(self) -> None:
        self._integral = 0.0
        self._previous_error: float | None = None

    @staticmethod
    def _validate_input(
        name: str,
        value: Any,
        positive: bool = False,
    ) -> None:
        if isinstance(value, bool) or not isinstance(
            value,
            (int, float),
        ):
            raise TypeError(
                f"{name} must be a number."
            )

        if not math.isfinite(value):
            raise ValueError(
                f"{name} must be finite."
            )

        if positive and value <= 0:
            raise ValueError(
                f"{name} must be positive."
            )