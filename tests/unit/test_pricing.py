import pytest
from src.pricing import parse_price, format_currency, apply_discount, add_tax, bulk_total


"""
Pytest Features Used in This File
--------------------------------
1. @pytest.mark.parametrize:
   - Runs the same test function with multiple sets of input values.
   - Used in all tests (parse_price, format_currency, apply_discount, add_tax)
     to check both valid and invalid cases efficiently.

2. pytest.raises(ExceptionType):
   - Verifies that certain inputs correctly raise an exception.
   - Used in tests for invalid parse_price, invalid apply_discount, and invalid add_tax.

3. pytest.approx():
   - Allows approximate comparison for floating-point calculations (to avoid rounding errors).
   - Used in tests for apply_discount, add_tax, and bulk_total.

4. @pytest.fixture():
   - Creates reusable test data or setup.
   - Used to define simple_price_list for bulk_total tests.

5. Default arguments and positional/keyword arguments:
   - Verified in add_tax() and bulk_total() tests to ensure correct default parameter behavior.

These features demonstrate key pytest capabilities:
parametrization, fixtures, exception handling, floating-point comparison, and reuse of setup data.
"""

# -----------------------------
# parse_price tests
# -----------------------------
@pytest.mark.parametrize("textPrice, expectedPrice", [
    ("$1,234.50", 1234.50),
    ("12.5", 12.5),
    (" $0.99 ", 0.99),
])
def test_valid_parse_price(textPrice, expectedPrice):
    assert parse_price(textPrice) == expectedPrice


@pytest.mark.parametrize("text", ["", "abc", "$12,34,56"])
def test_invalid_parse_price(text):
    with pytest.raises(ValueError):
        parse_price(text)


# -----------------------------
# format_currency tests
# -----------------------------
@pytest.mark.parametrize("price, expected", [
    (1234.5, "$1234.50"),
    (12534.5678, "$12534.57"),
    (0.9, "$0.90"),
])
def test_format_currency(price, expected):
    assert format_currency(price) == expected



# -----------------------------
# apply_discount tests
# -----------------------------
@pytest.mark.parametrize("price, percent, expected", [
    (100, 0, 100.0),
    (200, 25, 150.0),
    (0, 10, 0.0),
    (123.45, 5, 117.2775),
])
def test_apply_discount(price, percent, expected):
    assert apply_discount(price, percent) == pytest.approx(expected)


@pytest.mark.parametrize("price, percent", [
    (100, -1),
    (50, -0.1),
    (100, 120),
])
def test_invalid_apply_discount(price, percent):
    with pytest.raises(ValueError):
        apply_discount(price, percent)


# -----------------------------
# add_tax tests
# -----------------------------
@pytest.mark.parametrize("price, rate, expected", [
    (100, 0.07, 107.0),
    (100, 0, 100.0),
    (12.34, 0.07, 13.2038),
])
def test_valid_add_tax(price, rate, expected):
    assert add_tax(price, rate) == pytest.approx(expected)


def test_add_tax_default_rate():
    # This checks the default rate of 0.07 (7%)
    assert add_tax(100) == pytest.approx(107.0)


@pytest.mark.parametrize("price, rate", [
    (100, -0.06),  # negative tax
    (0, -0.05),    # zero price but negative tax
    (50, -1),      # large negative tax
])
def test_invalid_add_tax(price, rate):
    with pytest.raises(ValueError):
        add_tax(price, rate)

# -----------------------------
# bulk_total (simple list)
# -----------------------------

@pytest.fixture()
def simple_price_list():
    return [50.0, 50.0, 50.0]  # subtotal = 150.0



# discount 0%, default tax 7%
def test_bulk_total_default(simple_price_list):
    subtotal = sum(simple_price_list)              # 150.0
    assert bulk_total(simple_price_list) == pytest.approx(subtotal * 1.07)



def test_bulk_total_with_discount_and_tax(simple_price_list):
    # 20% discount, 10% tax
    subtotal = sum(simple_price_list)              # 150.0
    after_discount = subtotal * (1 - 0.20)         # 120.0
    expected_total = after_discount * (1 + 0.10)   # 132.0

    result = bulk_total(simple_price_list, discount_percent=20, tax_rate=0.10)
    assert result == pytest.approx(expected_total)