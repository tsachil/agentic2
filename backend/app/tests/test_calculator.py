import pytest
from app.tools_registry import tool_service

@pytest.mark.asyncio
async def test_calculator_basic_math():
    """Test standard valid math operations."""
    result = tool_service._calculator("1 + 1")
    assert result == "2"

    result = tool_service._calculator("(10 * 5) / 2")
    assert result == "25.0"

@pytest.mark.asyncio
async def test_calculator_block_exponentiation():
    """Test that exponentiation (**) is blocked."""
    result = tool_service._calculator("2**10")
    assert "Error: Exponentiation (**) not allowed" in result

@pytest.mark.asyncio
async def test_calculator_block_long_input():
    """Test that input longer than 300 chars is blocked."""
    long_expr = "1+" * 200 + "1"  # > 300 chars
    result = tool_service._calculator(long_expr)
    assert "Error: Expression too long" in result

@pytest.mark.asyncio
async def test_calculator_block_invalid_chars():
    """Test that non-whitelisted characters are blocked."""
    result = tool_service._calculator("import os")
    assert "Error: Invalid characters" in result

    result = tool_service._calculator("2^10")  # ^ is not in whitelist
    assert "Error: Invalid characters" in result

@pytest.mark.asyncio
async def test_calculator_error_handling():
    """Test handling of math errors (e.g. division by zero)."""
    result = tool_service._calculator("1/0")
    assert "Error calculating: division by zero" in result
