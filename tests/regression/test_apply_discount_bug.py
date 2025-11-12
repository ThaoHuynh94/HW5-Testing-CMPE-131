# tests/regression/test_apply_discount_bug.py
from src.pricing import apply_discount

def test_apply_discount_regression():
    """
    Regression test to confirm the discount formula is correct.
    The correct discounted price for 10% off of $100 should be $90.00.
    This test would FAIL with the original buggy version
    (which subtracted price * percent instead of price * (percent/100)).
    """
    result = apply_discount(100.0, 10)
    assert result == 90.0, (
        f"Expected 90.0,but we got {result}. "
        "Bug: please recheck your formula!")
    

