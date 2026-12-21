from abc import ABC, abstractmethod


class BaseMotor(ABC):
    @property
    @abstractmethod
    def current_speed(self) -> float:
        pass

    @property
    @abstractmethod
    def is_running(self) -> bool:
        pass

    @abstractmethod
    def set_speed(self, speed: float) -> None:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    @abstractmethod
    def release(self) -> None:
        pass