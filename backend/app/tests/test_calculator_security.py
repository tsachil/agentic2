import pytest
from app.tools_registry import tool_service

def test_calculator_valid_math():
    """Test that valid mathematical expressions work."""
    assert tool_service._calculator("1+1") == "2"
    assert tool_service._calculator("2*3") == "6"
    assert tool_service._calculator("10/2") == "5.0"
    assert tool_service._calculator("(3+2)*4") == "20"

def test_calculator_blocks_exponentiation():
    """Test that exponentiation (**) is blocked to prevent DoS."""
    # This should fail if the security check is missing
    result = tool_service._calculator("2**3")
    assert result == "Error: Exponentiation is not allowed"

def test_calculator_blocks_long_input():
    """Test that input longer than 300 characters is blocked."""
    long_expr = "1" * 301
    result = tool_service._calculator(long_expr)
    assert result == "Error: Expression too long"

def test_calculator_invalid_chars():
    """Test that invalid characters are still blocked by the existing whitelist."""
    assert tool_service._calculator("print('hello')") == "Error: Invalid characters in expression"
    assert tool_service._calculator("__import__('os')") == "Error: Invalid characters in expression"
