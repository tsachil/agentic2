import pytest
from app.tools_registry import tool_service

def test_calculator_valid_basic():
    """Test basic arithmetic operations."""
    result = tool_service._calculator("1 + 2")
    assert result == "3"
    result = tool_service._calculator("10 - 4")
    assert result == "6"
    result = tool_service._calculator("3 * 5")
    assert result == "15"
    result = tool_service._calculator("20 / 4")
    assert result == "5.0"

def test_calculator_valid_float():
    """Test floating point arithmetic."""
    result = tool_service._calculator("2.5 + 3.5")
    assert result == "6.0"
    result = tool_service._calculator("10.5 * 2")
    assert result == "21.0"

def test_calculator_valid_parentheses():
    """Test parentheses usage."""
    result = tool_service._calculator("(2 + 3) * 4")
    assert result == "20"
    result = tool_service._calculator("2 + (3 * 4)")
    assert result == "14"

def test_calculator_invalid_syntax():
    """Test invalid syntax handling."""
    result = tool_service._calculator("1 + +")
    assert "Error" in result
    result = tool_service._calculator("1 +")
    assert "Error" in result

def test_calculator_security_function_call():
    """Test blocked function calls."""
    result = tool_service._calculator("__import__('os').system('ls')")
    # Current implementation might catch this as "Invalid characters" or "Error"
    assert "Error" in result

def test_calculator_security_assignment():
    """Test blocked assignment."""
    result = tool_service._calculator("x = 5")
    assert "Error" in result

def test_calculator_security_attribute_access():
    """Test blocked attribute access."""
    result = tool_service._calculator("(1).__class__")
    assert "Error" in result

def test_calculator_security_exponentiation():
    """Test blocked exponentiation (if intended to be blocked)."""
    # The original implementation blocked ** via whitelist.
    # The new AST implementation should also block it if we don't include ast.Pow.
    result = tool_service._calculator("2 ** 3")
    assert "Error" in result
