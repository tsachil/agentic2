import pytest
from app.tools_registry import tool_service

@pytest.mark.asyncio
async def test_calculator_valid_expressions():
    # Test valid basic math
    result = tool_service._calculator("1 + 1")
    assert result == "2"

    result = tool_service._calculator("10 * 5")
    assert result == "50"

    result = tool_service._calculator("(3 + 2) * 4")
    assert result == "20"

    result = tool_service._calculator("10 / 2")
    assert result == "5.0"

    result = tool_service._calculator("-5 + 3")
    assert result == "-2"

@pytest.mark.asyncio
async def test_calculator_blocks_exponentiation():
    # Test that exponentiation (**) is blocked to prevent DoS
    # The current implementation allows it, so this test is expected to fail initially.
    result = tool_service._calculator("2 ** 3")
    assert "Error" in result, "Exponentiation should be blocked"
    assert "not allowed" in result or "Invalid" in result

@pytest.mark.asyncio
async def test_calculator_blocks_invalid_chars():
    # Test that invalid characters are blocked
    result = tool_service._calculator("import os")
    assert "Error" in result

    result = tool_service._calculator("__import__('os').system('ls')")
    assert "Error" in result

@pytest.mark.asyncio
async def test_calculator_length_limit():
    # Test that extremely long expressions are blocked
    long_expr = "1 + " * 1000 + "1"
    result = tool_service._calculator(long_expr)
    assert "Error" in result
    assert "too long" in result or "limit" in result

@pytest.mark.asyncio
async def test_calculator_division_by_zero():
    result = tool_service._calculator("1 / 0")
    assert "Error" in result
