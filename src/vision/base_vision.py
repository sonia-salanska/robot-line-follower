from abc import ABC, abstractmethod

import numpy as np


class BaseVision(ABC):
    @abstractmethod
    def process(
        self,
        frame: np.ndarray | None,
    ) -> np.ndarray | None:
        pass