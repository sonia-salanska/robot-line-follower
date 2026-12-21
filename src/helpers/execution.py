from collections.abc import Callable


def execute_actions(
    *actions: Callable[[], None],
    error_message: str
) -> None:
    errors: list[Exception] = []

    for action in actions:
        try:
            action()

        except Exception as error:
            errors.append(error)

    if errors:
        raise ExceptionGroup(
            error_message,
            errors
        )
