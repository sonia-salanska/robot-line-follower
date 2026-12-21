from enum import Enum, auto


class RobotState(Enum):
    INITIALIZING = auto()
    IDLE = auto()
    RUNNING = auto()
    LINE_LOST = auto()
    STOPPED = auto()
    ERROR = auto()
    SHUTDOWN = auto()


class StateMachine:
    def __init__(
        self,
        initial_state: RobotState = RobotState.INITIALIZING,
    ) -> None:
        self.current_state = initial_state

    @property
    def current_state(self) -> RobotState:
        return self._current_state

    @current_state.setter
    def current_state(self, new_state: RobotState) -> None:
        if not isinstance(new_state, RobotState):
            raise TypeError(
                "The new state must be an instance of RobotState."
            )

        self._current_state = new_state