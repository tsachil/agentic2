
import pytest
from app.tools_registry import ToolService
import asyncio

@pytest.fixture
def service():
    return ToolService()

def test_calculator_valid_expressions(service):
    """Test valid mathematical expressions."""
    assert service._calculator("1+1") == "2"
    assert service._calculator("10*5") == "50"
    assert service._calculator("100/10") == "10.0"
    assert service._calculator("(2+3)*4") == "20"
    assert service._calculator("1.5+2.5") == "4.0"

def test_calculator_invalid_characters(service):
    """Test that invalid characters are rejected."""
    assert "Error: Invalid characters" in service._calculator("import os")
    assert "Error: Invalid characters" in service._calculator("sys.exit()")
    assert "Error: Invalid characters" in service._calculator("2^3")  # ^ is not in whitelist

def test_calculator_exponentiation_blocked(service):
    """Test that exponentiation is blocked to prevent DoS."""
    result = service._calculator("2**3")
    assert "Error: Exponentiation is not allowed" in result

def test_calculator_length_limit(service):
    """Test that input length is limited."""
    long_expression = "1" + "+1" * 1000  # 3001 chars
    result = service._calculator(long_expression)
    assert "Error: Expression too long" in result

def test_calculator_nested_exponentiation_dos(service):
    """Test that nested exponentiation is blocked."""
    result = service._calculator("9**9**4")
    assert "Error" in result, "Nested exponentiation should be blocked"
