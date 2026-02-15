import pytest
from app.tools_registry import ToolService

def test_calculator_exponentiation_blocked():
    service = ToolService()
    # Now this should be blocked
    result = service._calculator("2**3")
    assert result == "Error: Exponentiation is not allowed"

def test_calculator_length_limit_enforced():
    service = ToolService()
    # Create a long expression: "1+1+1..."
    long_expr = "1+" * 200 + "1"
    assert len(long_expr) > 300

    # Now this should be blocked
    result = service._calculator(long_expr)
    assert result == "Error: Expression too long"

def test_calculator_valid_math_still_works():
    service = ToolService()
    result = service._calculator("2+3*4")
    assert result == "14"
