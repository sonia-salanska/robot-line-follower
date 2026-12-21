#!/usr/bin/env python3

import argparse
from pathlib import Path

from src.config.loader import load_config
from src.hardware.robot import LineFollower
from src.vision.numpy_vision import NumPyVision
from src.vision.track_analyzer import TrackAnalyzer
from src.control.pid import PIDController
from src.control.line_follower_controller import LineFollowerController
from src.application.robot_app import RobotApplication


DEFAULT_CONFIG_PATH = (
    Path(__file__).resolve().parent / "config" / "robot.json"
)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Line follower robot application."
    )

    parser.add_argument(
        "config",
        nargs="?",
        type=Path,
        default=DEFAULT_CONFIG_PATH,
        help=(
            "Path to the robot configuration JSON file. "
            f"Default: {DEFAULT_CONFIG_PATH}"
        ),
    )

    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    config = load_config(args.config)

    robot = LineFollower(config.hardware)

    try:
        vision = NumPyVision(config.vision)

        track_analyzer = TrackAnalyzer(config.track_analysis)

        pid = PIDController(config.pid)

        controller = LineFollowerController(
            vision=vision,
            track_analyzer=track_analyzer,
            pid=pid,
            control_config=config.control,
            runtime_config=config.runtime,
        )

        app = RobotApplication(
            config=config,
            robot=robot,
            controller=controller,
        )

    except Exception as init_error:
        try:
            robot.release()
        except Exception as cleanup_error:
            init_error.add_note(
                f"Failed to release robot after initialization "
                f"failure: {repr(cleanup_error)}"
            )
        raise

    app.run()


if __name__ == "__main__":
    main()