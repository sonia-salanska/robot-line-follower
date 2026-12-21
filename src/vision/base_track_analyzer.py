from abc import ABC, abstractmethod

import numpy as np


class BaseTrackAnalyzer(ABC):

    @abstractmethod
    def analyze(self, mask: np.ndarray | None) -> float | None:
        pass