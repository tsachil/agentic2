import pytest
from app.tools_registry import tool_service

@pytest.mark.asyncio
async def test_calculator_valid_addition():
    result = tool_service._calculator("2 + 2")
    assert result == "4"

@pytest.mark.asyncio
async def test_calculator_blocks_exponentiation():
    result = tool_service._calculator("2 ** 10")
    assert "Error" in result
    assert "Exponentiation is not allowed" in result

@pytest.mark.asyncio
async def test_calculator_blocks_long_input():
    long_expr = "1" + "+1" * 200 # Length 401
    result = tool_service._calculator(long_expr)
    assert "Error" in result
    assert "Input too long" in result
