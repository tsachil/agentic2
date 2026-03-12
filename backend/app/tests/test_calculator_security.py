import pytest
from app.tools_registry import tool_service

def test_calculator_security():
    # Test valid
    assert tool_service._calculator("2 + 2") == "4"
    assert tool_service._calculator("10 * 5") == "50"

    # Test length limit
    long_expr = "1" + " + 1" * 50
    assert tool_service._calculator(long_expr) == "Error: Expression too long"

    # Test ** blocking
    assert tool_service._calculator("9**99") == "Error: Exponentiation is not allowed"

    # Test invalid chars
    assert tool_service._calculator("import os") == "Error: Invalid characters in expression"
