import pytest
from app.tools_registry import tool_service

def test_calculator_valid_expression():
    result = tool_service._calculator("1 + 1")
    assert result == "2"

def test_calculator_exponentiation_blocked():
    # Should block ** to prevent DoS
    result = tool_service._calculator("10**100")
    assert "Error" in result
    assert "Exponentiation" in result or "Invalid characters" in result

def test_calculator_length_limit():
    # Should block expressions longer than 300 chars
    long_expr = "1" + "+1" * 200
    # 1 + 1*200 = 1 + 200*2 = 401 chars
    assert len(long_expr) > 300
    result = tool_service._calculator(long_expr)
    assert "Error" in result
    assert "too long" in result

def test_calculator_invalid_chars():
    result = tool_service._calculator("import os")
    assert "Error" in result
    assert "Invalid characters" in result
