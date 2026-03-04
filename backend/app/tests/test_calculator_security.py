import pytest
from backend.app.tools_registry import tool_service

def test_calculator_valid_math():
    assert tool_service._calculator("2 + 2") == "4"
    assert tool_service._calculator("3 * (4 + 5)") == "27"
    assert tool_service._calculator("10 / 2 - 1") == "4.0"

def test_calculator_blocks_exponentiation():
    assert tool_service._calculator("2 ** 3") == "Error: Exponentiation not allowed"

def test_calculator_length_limit():
    long_expr = "1" + " + 1" * 200
    assert tool_service._calculator(long_expr) == "Error: Expression too long"

def test_calculator_invalid_chars():
    assert tool_service._calculator("import os; os.system('id')") == "Error: Invalid characters in expression"
    assert tool_service._calculator("__import__('os')") == "Error: Invalid characters in expression"
