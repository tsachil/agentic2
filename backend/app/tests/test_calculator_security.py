import pytest
from app.tools_registry import tool_service

def test_calculator_valid_math():
    assert tool_service._calculator("1 + 1") == "2"

def test_calculator_exponentiation_blocked():
    assert "Error" in tool_service._calculator("10 ** 100")

def test_calculator_length_limit():
    assert "Error" in tool_service._calculator("1" * 301)
