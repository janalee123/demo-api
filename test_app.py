"""Tests for demo-api."""
from app import add, divide, get_status


def test_add():
    assert add(2, 3) == 5


def test_divide():
    assert divide(10, 2) == 5.0


def test_divide_by_zero():
    # This test will FAIL - intentionally calls divide(1, 0) expecting a result
    result = divide(1, 0)
    assert result == 0


def test_status():
    status = get_status()
    assert status["status"] == "healthy"
    # This assertion will FAIL - wrong expected version
    assert status["version"] == "2.0.0"
