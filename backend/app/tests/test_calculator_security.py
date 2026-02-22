import pytest
from app.tools_registry import tool_service

def test_calculator_valid_math():
    """Test valid mathematical expressions."""
    assert tool_service._calculator("2 + 2") == "4"
    assert tool_service._calculator("10 / 2") == "5.0"
    assert tool_service._calculator("(3 * 4) + 5") == "17"

def test_calculator_block_exponentiation():
    """Test that exponentiation is blocked to prevent DoS."""
    # This should return an error message, not calculate
    result = tool_service._calculator("2 ** 10")
    assert "Error" in result
    assert "exponentiation" in result.lower() or "invalid" in result.lower()

def test_calculator_length_limit():
    """Test that input length is limited."""
    # Create a long expression that is otherwise valid
    long_expr = "1 + " * 200 + "1" # 4 chars * 200 = 800 chars
    result = tool_service._calculator(long_expr)
    assert "Error" in result
    assert "too long" in result.lower()

def test_calculator_invalid_chars():
    """Test that invalid characters are rejected."""
    assert "Error" in tool_service._calculator("import os")
    assert "Error" in tool_service._calculator("2 + a")
