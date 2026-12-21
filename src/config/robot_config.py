from dataclasses import dataclass

from src.config.hardware_config import HardwareConfig
from src.config.vision_config import VisionConfig, TrackAnalysisConfig
from src.config.control_config import ControlConfig, PIDConfig
from src.config.runtime_config import RuntimeConfig


@dataclass(frozen=True, slots=True)
class RobotConfig:
    hardware: HardwareConfig
    vision: VisionConfig
    track_analysis: TrackAnalysisConfig
    control: ControlConfig
    pid: PIDConfig
    runtime: RuntimeConfig

    def __post_init__(self) -> None:
        expected_types = (
            ("hardware", self.hardware, HardwareConfig),
            ("vision", self.vision, VisionConfig),
            ("track_analysis", self.track_analysis, TrackAnalysisConfig),
            ("control", self.control, ControlConfig),
            ("pid", self.pid, PIDConfig),
            ("runtime", self.runtime, RuntimeConfig),
        )

        for name, value, expected_type in expected_types:
            if not isinstance(value, expected_type):
                raise ValueError(
                    f"{name} must be an instance of "
                    f"{expected_type.__name__}."
                )

        self._validate_motor_speeds()

    def _validate_motor_speeds(self) -> None:
        base_speed = self.control.base_speed
        pid = self.pid

        left_min = base_speed + pid.min_output
        left_max = base_speed + pid.max_output

        right_min = base_speed - pid.max_output
        right_max = base_speed - pid.min_output

        left_motor = self.hardware.left_motor
        right_motor = self.hardware.right_motor

        if left_min < left_motor.min_speed:
            raise ValueError(
                "Left motor minimum speed is outside its configured range."
            )

        if left_max > left_motor.max_speed:
            raise ValueError(
                "Left motor maximum speed is outside its configured range."
            )

        if right_min < right_motor.min_speed:
            raise ValueError(
                "Right motor minimum speed is outside its configured range."
            )

        if right_max > right_motor.max_speed:
            raise ValueError(
                "Right motor maximum speed is outside its configured range."
            )

