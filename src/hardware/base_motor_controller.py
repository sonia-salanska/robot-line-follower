from abc import ABC, abstractmethod


class BaseMotorController(ABC):

    @property
    @abstractmethod
    def left_speed(self) -> float:
        pass

    @property
    @abstractmethod
    def right_speed(self) -> float:
        pass

    @abstractmethod
    def move(self, left_speed: float, right_speed: float) -> None:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    @abstractmethod
    def release(self) -> None:
        pass
