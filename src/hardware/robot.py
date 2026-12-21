import numpy as np

from src.config.hardware_config import HardwareConfig
from src.hardware.base_robot import BaseRobot
from src.hardware.motor import DCMotor
from src.hardware.motor_controller import MotorController
from src.hardware.base_motor_controller import BaseMotorController
from src.hardware.base_camera import BaseCamera
from src.hardware.picamera import PiCamera
from src.helpers.execution import execute_actions


class LineFollower(BaseRobot):
    def __init__(self, config: HardwareConfig) -> None:
        self._release_attempted = False

        left_motor = DCMotor(config.left_motor)

        try:
            right_motor = DCMotor(config.right_motor)

        except Exception as init_error:
            try:
                left_motor.release()

            except Exception as cleanup_error:
                init_error.add_note(
                    "Failed to release left motor after "
                    f"initialization failure: {repr(cleanup_error)}"
                )

            raise

        self._motors: BaseMotorController = MotorController(
            left_motor=left_motor,
            right_motor=right_motor
        )

        try:
            self._camera: BaseCamera = PiCamera(config.camera)

        except Exception as init_error:
            try:
                self._motors.release()

            except Exception as cleanup_error:
                init_error.add_note(
                    "Failed to release motors after "
                    f"camera initialization failure: {repr(cleanup_error)}"
                )

            raise

    @property
    def motors(self) -> BaseMotorController:
        return self._motors

    @property
    def camera(self) -> BaseCamera:
        return self._camera

    def start(self) -> None:
        self._ensure_not_released()
        self._camera.start()

    def get_frame(self) -> np.ndarray | None:
        self._ensure_not_released()
        return self._camera.read_frame()

    def drive(
        self,
        left_speed: float,
        right_speed: float
    ) -> None:
        self._ensure_not_released()
        self._motors.move(left_speed, right_speed)

    def stop(self) -> None:
        self._ensure_not_released()
        self._motors.stop()

    def release(self) -> None:
        if self._release_attempted:
            return

        try:
            execute_actions(
                self.stop,
                self._camera.release,
                self._motors.release,
                error_message="Failed to release robot resources.",
            )

        finally:
            self._release_attempted = True

    def _ensure_not_released(self) -> None:
        if self._release_attempted:
            raise RuntimeError(
                "Robot release has been attempted."
            )