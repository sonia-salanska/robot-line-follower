from abc import ABC, abstractmethod
import numpy as np


class BaseCamera(ABC):
    @property
    @abstractmethod
    def width(self) -> int:
        pass

    @property
    @abstractmethod
    def height(self) -> int:
        pass

    @abstractmethod
    def start(self) -> None:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    @abstractmethod
    def read_frame(self) -> np.ndarray | None:
        pass

    @abstractmethod
    def release(self) -> None:
        pass