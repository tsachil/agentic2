import pytest
from app.tools_registry import tool_service

def test_calculator_valid_math():
    result = tool_service._calculator("1 + 1")
    assert result == "2"
    result = tool_service._calculator("2 * 3")
    assert result == "6"

def test_calculator_blocks_exponentiation():
    # This should fail initially as ** is allowed
    result = tool_service._calculator("2 ** 3")
    assert "Error" in result, "Exponentiation should be blocked"

def test_calculator_length_limit():
    # This should fail initially as there is no length limit
    long_expr = "1" + "+1" * 200 # 401 chars
    result = tool_service._calculator(long_expr)
    assert "Error" in result, "Expression too long should be blocked"

def test_calculator_invalid_chars():
    result = tool_service._calculator("import os")
    assert "Error" in result
