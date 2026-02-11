import pytest
from app.tools_registry import tool_service

@pytest.mark.asyncio
async def test_calculator_valid_math():
    result = tool_service._calculator("1 + 1")
    assert result == "2"

    result = tool_service._calculator("2 * 3")
    assert result == "6"

@pytest.mark.asyncio
async def test_calculator_exponentiation_vulnerability():
    # This test verifies the fix.
    result = tool_service._calculator("2 ** 3")
    assert result == "Error: Exponentiation not allowed"

@pytest.mark.asyncio
async def test_calculator_length_vulnerability():
    # This test verifies the fix.
    long_expr = "1" + "+1" * 500
    assert len(long_expr) > 300
    result = tool_service._calculator(long_expr)
    assert result == "Error: Expression too long"
