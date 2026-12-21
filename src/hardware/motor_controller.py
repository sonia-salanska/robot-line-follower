from src.hardware.base_motor import BaseMotor
from src.hardware.base_motor_controller import BaseMotorController
from src.helpers.execution import execute_actions


class MotorController(BaseMotorController):
    def __init__(
        self,
        left_motor: BaseMotor,
        right_motor: BaseMotor,
    ) -> None:
        self._left_motor = left_motor
        self._right_motor = right_motor
        self._release_attempted = False

    @property
    def left_speed(self) -> float:
        return self._left_motor.current_speed

    @property
    def right_speed(self) -> float:
        return self._right_motor.current_speed

    def move(self, left_speed: float, right_speed: float) -> None:
        self._ensure_not_released()

        try:
            self._left_motor.set_speed(left_speed)
            self._right_motor.set_speed(right_speed)

        except Exception as move_error:
            try:
                self.stop()
            except Exception as stop_error:
                raise ExceptionGroup(
                    "Motor movement and stopping failed.",
                    [move_error, stop_error],
                ) from None

            raise

    def stop(self) -> None:
        execute_actions(
            self._left_motor.stop,
            self._right_motor.stop,
            error_message="Failed to stop motors."
        )

    def release(self) -> None:
        if self._release_attempted:
            return

        try:
            execute_actions(
                self._left_motor.release,
                self._right_motor.release,
                error_message="Failed to release motors."
            )
        finally:
            self._release_attempted = True

    def _ensure_not_released(self) -> None:
        if self._release_attempted:
            raise RuntimeError(
                "Motor controller release has been attempted."
            )