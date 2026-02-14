import pytest
from app.tools_registry import tool_service

def test_calculator_valid_math():
    """Test that valid math operations still work."""
    assert tool_service._calculator("1 + 1") == "2"
    assert tool_service._calculator("2 * 3") == "6"
    assert tool_service._calculator("10 / 2") == "5.0"
    assert tool_service._calculator("(2 + 3) * 4") == "20"

def test_calculator_blocks_exponentiation():
    """Test that exponentiation (**) is blocked to prevent DoS."""
    # This should fail if the vulnerability is present
    result = tool_service._calculator("10 ** 2")
    assert "Error" in result, "Exponentiation should be blocked"
    assert "**" not in result, "Should not return the evaluated result"

def test_calculator_blocks_long_input():
    """Test that extremely long input is blocked."""
    long_input = "1" + "+1" * 1000
    result = tool_service._calculator(long_input)
    assert "Error" in result, "Long input should be blocked"
