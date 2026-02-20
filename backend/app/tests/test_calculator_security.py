import pytest
from app.tools_registry import tool_service

def test_calculator_valid_expressions():
    # Basic math
    assert tool_service._calculator("1+1") == "2"
    assert tool_service._calculator("10*5") == "50"
    assert tool_service._calculator("10/2") == "5.0"
    assert tool_service._calculator("(3+2)*4") == "20"

def test_calculator_blocks_exponentiation():
    # Should block **
    result = tool_service._calculator("2**10")
    assert "Error: Exponentiation is not allowed" in result

    result = tool_service._calculator("10**100")
    assert "Error: Exponentiation is not allowed" in result

def test_calculator_length_limit():
    # Should block long expressions (> 300 chars)
    long_expr = "1+" * 150 + "1" # 301 chars
    result = tool_service._calculator(long_expr)
    assert "Error: Expression too long" in result

def test_calculator_invalid_characters():
    # Should block characters not in whitelist
    result = tool_service._calculator("__import__('os')")
    assert "Error: Invalid characters in expression" in result

    result = tool_service._calculator("a+b")
    assert "Error: Invalid characters in expression" in result
