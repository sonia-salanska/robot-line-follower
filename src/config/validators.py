import math


def validate_number(name: str, value: object) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number.")

    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite.")


def validate_integer(name: str, value: object) -> None:
    if type(value) is not int:
        raise ValueError(f"{name} must be an integer.")

def validate_positive(name: str, value: int | float) -> None:
    validate_number(name, value)

    if value <= 0:
        raise ValueError(f"{name} must be positive.")


def validate_non_negative(name: str, value: int | float) -> None:
    validate_number(name, value)

    if value < 0:
        raise ValueError(f"{name} must not be negative.")

def validate_range(
    name: str,
    value: int | float,
    minimum: int | float,
    maximum: int | float,
) -> None:
    if not minimum <= value <= maximum:
        raise ValueError(
            f"{name} must be between {minimum} and {maximum}."
        )

def validate_less_than(
    first_name: str,
    first_value: int | float,
    second_name: str,
    second_value: int | float,
) -> None:
    if first_value >= second_value:
        raise ValueError(
            f"{first_name} must be less than {second_name}."
        )