import pytest
from app.tools_registry import tool_service

def test_calculator_valid_expression():
    """Test that valid mathematical expressions work correctly."""
    result = tool_service._calculator("2 + 2")
    assert result == "4"

    result = tool_service._calculator("10 * 5")
    assert result == "50"

    result = tool_service._calculator("(3 + 4) * 2")
    assert result == "14"

def test_calculator_blocks_exponentiation():
    """Test that exponentiation (**) is blocked to prevent DoS."""
    # This should fail if the vulnerability exists
    result = tool_service._calculator("10**100")
    assert "Error" in result
    assert "**" not in result # Should not execute
    # Ideally checking for specific error message if possible, but "Error" is good enough for now.

def test_calculator_length_limit():
    """Test that input length is limited to 300 characters to prevent DoS."""
    # Create a long expression: "1+1+..."
    long_expr = "1+" * 200 + "1" # Length > 400
    assert len(long_expr) > 300

    # This should fail if the vulnerability exists
    result = tool_service._calculator(long_expr)
    assert "Error" in result
    # We expect a length error, not a successful calculation result (which would be a number)

def test_calculator_invalid_chars():
    """Test that invalid characters are blocked."""
    result = tool_service._calculator("import os")
    assert "Error: Invalid characters" in result
