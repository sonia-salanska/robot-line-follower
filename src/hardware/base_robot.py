from abc import ABC, abstractmethod

import numpy as np

from src.hardware.base_motor_controller import BaseMotorController
from src.hardware.base_camera import BaseCamera


class BaseRobot(ABC):
    @property
    @abstractmethod
    def motors(self) -> BaseMotorController:
        pass

    @property
    @abstractmethod
    def camera(self) -> BaseCamera:
        pass

    @abstractmethod
    def start(self) -> None:
        pass

    @abstractmethod
    def get_frame(self) -> np.ndarray | None:
        pass

    @abstractmethod
    def drive(self, left_speed: float, right_speed: float) -> None:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    @abstractmethod
    def release(self) -> None:
        pass