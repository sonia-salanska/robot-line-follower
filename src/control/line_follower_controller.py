import numpy as np

from src.config.control_config import ControlConfig
from src.config.runtime_config import RuntimeConfig
from src.control.pid import PIDController
from src.vision.base_track_analyzer import BaseTrackAnalyzer
from src.vision.base_vision import BaseVision

class LineFollowerController:
    def __init__(
        self,
        vision: BaseVision,
        track_analyzer: BaseTrackAnalyzer,
        pid: PIDController,
        control_config: ControlConfig,
        runtime_config: RuntimeConfig,
    ) -> None:
        self._vision = vision
        self._track_analyzer = track_analyzer
        self._pid = pid

        self._base_speed = control_config.base_speed
        self._deadband = control_config.deadband
        self._max_lost_frames = runtime_config.max_lost_frames

        self._lost_line_counter = 0
        self._last_correction = 0.0

    def compute_motor_speeds(
        self,
        frame: np.ndarray | None,
        dt: float,
    ) -> tuple[float, float] | None:
        mask = self._vision.process(frame)
        error = self._track_analyzer.analyze(mask)

        if error is None:
            self._lost_line_counter += 1

            if self._lost_line_counter > self._max_lost_frames:
                return None

            correction = self._last_correction

        else:
            self._lost_line_counter = 0

            if abs(error) < self._deadband:
                error = 0.0

            correction = self._pid.update(error, dt)
            self._last_correction = correction

        left_speed = self._base_speed + correction
        right_speed = self._base_speed - correction

        return left_speed, right_speed

    def reset_pid(self) -> None:
        self._pid.reset()
        self._last_correction = 0.0
        self._lost_line_counter = 0
