import pytest
from app.tools_registry import tool_service

def test_calculator_valid_math():
    result = tool_service._calculator("1 + 1")
    assert result == "2"

    result = tool_service._calculator("(10 * 5) / 2")
    assert result == "25.0"

def test_calculator_invalid_chars():
    result = tool_service._calculator("import os")
    assert "Error: Invalid characters" in result

def test_calculator_exponentiation_blocked():
    # This currently passes (or hangs if large), but we want it to be blocked
    result = tool_service._calculator("2**3")
    assert "Error: Exponentiation is not allowed" in result

def test_calculator_length_limit():
    long_expr = "1" + "+1" * 300
    result = tool_service._calculator(long_expr)
    assert "Error: Expression too long" in result
