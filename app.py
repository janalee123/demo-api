"""Demo API service."""


def add(a: int, b: int) -> int:
    return a + b


def divide(a: int, b: int) -> float:
    return a / b


def get_status() -> dict:
    return {"status": "healthy", "version": "1.0.0"}
