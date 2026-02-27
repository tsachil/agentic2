import pytest
from app.tools_registry import tool_service

def test_calculator_valid_math():
    """Test that valid mathematical expressions are still calculated correctly."""
    assert tool_service._calculator("1+1") == "2"
    assert tool_service._calculator("10*5") == "50"
    assert tool_service._calculator("100/10") == "10.0"
    assert tool_service._calculator("(3+2)*4") == "20"

def test_calculator_blocks_exponentiation():
    """Test that exponentiation (**) is blocked to prevent DoS."""
    result = tool_service._calculator("2**100")
    assert "Error: Exponentiation is not allowed" in result

def test_calculator_blocks_long_input():
    """Test that inputs exceeding the length limit are rejected."""
    long_input = "1" + "+1" * 200  # Length > 300
    result = tool_service._calculator(long_input)
    assert "Error: Expression too long" in result

def test_calculator_invalid_chars():
    """Test that invalid characters are still rejected."""
    assert "Error: Invalid characters" in tool_service._calculator("print('hello')")
    assert "Error: Invalid characters" in tool_service._calculator("import os")
