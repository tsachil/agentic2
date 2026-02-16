import pytest
from app.tools_registry import tool_service

@pytest.mark.asyncio
async def test_calculator_valid_math():
    """Test valid mathematical expressions."""
    # Using private method directly for unit testing
    result = tool_service._calculator("1 + 1")
    assert result == "2"

    result = tool_service._calculator("10 * 5")
    assert result == "50"

    result = tool_service._calculator("(2 + 3) * 4")
    assert result == "20"

@pytest.mark.asyncio
async def test_calculator_exponentiation_blocked():
    """Test that exponentiation is blocked to prevent DoS."""
    # Currently this allows it, so this test is expected to fail until the fix is applied.
    # But we write the test for the DESIRED behavior.
    result = tool_service._calculator("2 ** 3")
    assert "Error" in result
    assert "Exponentiation" in result or "Invalid" in result

@pytest.mark.asyncio
async def test_calculator_length_limit():
    """Test that excessively long expressions are blocked."""
    long_expr = "1" + "+1" * 200 # Length ~400
    result = tool_service._calculator(long_expr)
    assert "Error" in result
    assert "too long" in result

@pytest.mark.asyncio
async def test_calculator_invalid_chars():
    """Test that invalid characters are blocked."""
    result = tool_service._calculator("import os")
    assert "Error" in result

    result = tool_service._calculator("__import__")
    assert "Error" in result
