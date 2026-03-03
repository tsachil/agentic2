import pytest
from app.tools_registry import tool_service

def test_calculator_basic_math():
    result = tool_service._calculator("2 + 2")
    assert result == "4"

    result = tool_service._calculator("10 * 5 / 2 - 3")
    assert result == "22.0"

def test_calculator_blocks_exponentiation():
    result = tool_service._calculator("9**9")
    assert result == "Error: Exponentiation is not allowed"

def test_calculator_enforces_length_limit():
    long_expression = "1 + " * 150 + "1"
    result = tool_service._calculator(long_expression)
    assert result == "Error: Expression too long"

def test_calculator_blocks_invalid_characters():
    result = tool_service._calculator("import os; os.system('ls')")
    assert result == "Error: Invalid characters in expression"
