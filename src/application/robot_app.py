import time

from src.config.robot_config import RobotConfig
from src.hardware.base_robot import BaseRobot
from src.control.line_follower_controller import LineFollowerController
from src.application.state_machine import StateMachine, RobotState


class RobotApplication:
    def __init__(
        self,
        config: RobotConfig,
        robot: BaseRobot,
        controller: LineFollowerController,
    ) -> None:
        self._config = config
        self._robot = robot
        self._controller = controller

        self._state_machine = StateMachine()
        self._line_lost_timestamp: float | None = None

    @property
    def state(self) -> RobotState:
        return self._state_machine.current_state

    def _initialize(self) -> None:
        if self.state != RobotState.INITIALIZING:
            return

        self._robot.start()
        self._state_machine.current_state = RobotState.IDLE

    def _start(self) -> None:
        if self.state not in (
            RobotState.IDLE,
            RobotState.STOPPED,
        ):
            return

        self._controller.reset_pid()
        self._line_lost_timestamp = None

        self._state_machine.current_state = RobotState.RUNNING

    def _stop(self) -> None:
        if self.state not in (
            RobotState.RUNNING,
            RobotState.LINE_LOST,
        ):
            return

        self._robot.stop()

        self._state_machine.current_state = RobotState.STOPPED

    def _handle_line_lost(self) -> None:
        current_time = time.monotonic()

        if self._line_lost_timestamp is None:
            self._line_lost_timestamp = current_time

        self._state_machine.current_state = RobotState.LINE_LOST

        if (
            current_time - self._line_lost_timestamp
            >= self._config.runtime.line_loss_timeout
        ):
            self._stop()

    def run(self) -> None:
        try:
            self._initialize()
            self._start()

            last_time = time.monotonic()

            while self.state in (
                RobotState.RUNNING,
                RobotState.LINE_LOST,
            ):
                loop_start = time.monotonic()

                dt = min(
                    loop_start - last_time,
                    self._config.runtime.max_dt,
                )
                last_time = loop_start

                frame = self._robot.get_frame()

                if frame is None:
                    raise RuntimeError(
                        "Failed to capture camera frame."
                    )

                speeds = self._controller.compute_motor_speeds(
                    frame,
                    dt,
                )

                if speeds is None:
                    self._handle_line_lost()

                else:
                    self._line_lost_timestamp = None
                    self._state_machine.current_state = RobotState.RUNNING

                    left_speed, right_speed = speeds
                    self._robot.drive(left_speed, right_speed)

                elapsed = time.monotonic() - loop_start
                sleep_time = (
                    self._config.runtime.loop_interval - elapsed
                )

                if sleep_time > 0:
                    time.sleep(sleep_time)

        except KeyboardInterrupt:
            pass

        except Exception:
            self._state_machine.current_state = RobotState.ERROR
            raise

        finally:
            try:
                self._robot.release()
            finally:
                self._state_machine.current_state = RobotState.SHUTDOWN