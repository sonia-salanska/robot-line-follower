import json
from pathlib import Path

from src.config.hardware_config import (
    CameraConfig,
    HardwareConfig,
    MotorConfig
)
from src.config.vision_config import (
    VisionConfig,
    TrackAnalysisConfig
)
from src.config.control_config import (
    ControlConfig,
    PIDConfig
)
from src.config.runtime_config import RuntimeConfig
from src.config.robot_config import RobotConfig



def load_config(path: str | Path) -> RobotConfig:
    config_path = Path(path)

    try:
        with config_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

    except OSError as error:
        raise RuntimeError(
            f"Failed to read configuration file: {config_path}"
        ) from error

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON in configuration file: {config_path}"
        ) from error

    if not isinstance(data, dict):
        raise ValueError(
            "Configuration file must contain a JSON object."
        )

    try:
        hardware_data = data["hardware"]
        motors_data = hardware_data["motors"]

        return RobotConfig(
            hardware=HardwareConfig(
                left_motor=MotorConfig(**motors_data["left"]),
                right_motor=MotorConfig(**motors_data["right"]),
                camera=CameraConfig(**hardware_data["camera"]),
            ),
            vision=VisionConfig(**data["vision"]),
            track_analysis=TrackAnalysisConfig(
                **data["track_analysis"]
            ),
            control=ControlConfig(**data["control"]),
            pid=PIDConfig(**data["pid"]),
            runtime=RuntimeConfig(**data["runtime"]),
        )

    except KeyError as error:
        raise ValueError(
            f"Missing configuration key: {error.args[0]}"
        ) from error

    except TypeError as error:
        raise ValueError(
            f"Invalid configuration structure: {error}"
        ) from error