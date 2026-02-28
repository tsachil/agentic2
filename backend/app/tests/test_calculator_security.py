import pytest
from app.tools_registry import tool_service

def test_calculator_valid_math():
    result = tool_service._calculator("2 + 2")
    assert result == "4"

    result = tool_service._calculator("10 * (5 - 2)")
    assert result == "30"

    result = tool_service._calculator("10 / 2")
    assert result == "5.0"

def test_calculator_invalid_chars():
    result = tool_service._calculator("import os; os.system('ls')")
    assert "Error: Invalid characters in expression" in result

def test_calculator_blocked_exponentiation():
    result = tool_service._calculator("9**9**9")
    assert "Error: Exponentiation is not allowed" in result

def test_calculator_length_limit():
    expression = "1" + " + 1" * 100
    assert len(expression) > 300
    result = tool_service._calculator(expression)
    assert "Error: Expression too long" in result
