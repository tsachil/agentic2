import pytest
from backend.app.tools_registry import tool_service

def test_calculator_valid_math():
    result = tool_service._calculator("2 + 2")
    assert result == "4"

    result = tool_service._calculator("10 * 5 - 2")
    assert result == "48"

    result = tool_service._calculator("(3 + 4) * 2")
    assert result == "14"

def test_calculator_blocks_exponentiation():
    result = tool_service._calculator("9**9")
    assert result == "Error: Exponentiation not allowed"

    result = tool_service._calculator("2 ** 3")
    assert result == "Error: Exponentiation not allowed"

def test_calculator_enforces_length_limit():
    long_expression = "1 + " * 100 + "1"
    assert len(long_expression) > 300

    result = tool_service._calculator(long_expression)
    assert result == "Error: Expression too long"

def test_calculator_blocks_invalid_characters():
    result = tool_service._calculator("import os")
    assert result == "Error: Invalid characters in expression"
