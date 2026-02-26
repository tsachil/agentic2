import pytest
from app.tools_registry import tool_service

@pytest.mark.asyncio
async def test_calculator_exponentiation_blocked():
    # Attempt to use exponentiation, should be blocked to prevent DoS
    result = await tool_service._execute_builtin("calculator", {"expression": "2 ** 3"})
    # Expect an error message indicating it's not allowed
    assert "Error" in result
    # We'll refine the error message check after implementation, but for now expect failure
    # Initially this will fail because it returns "8"

@pytest.mark.asyncio
async def test_calculator_length_limit():
    # Attempt to use a very long expression
    long_expr = "1 + " * 1000 + "1"
    result = await tool_service._execute_builtin("calculator", {"expression": long_expr})
    assert "Error" in result
    # We'll refine the error message check after implementation

@pytest.mark.asyncio
async def test_calculator_valid_expression():
    # Verify valid expression still works
    result = await tool_service._execute_builtin("calculator", {"expression": "1 + 1"})
    assert result == "2"
