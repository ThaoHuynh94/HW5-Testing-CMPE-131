# src/pricing.py
import re


"""
optional spaces
optional $
1–3 digits
(optional comma + 3 digits) groups
(optional decimal .digits)
optional spaces
"""


import re

_PRICE_RE = re.compile(
    r"""^\s*                         # optional spaces
        \$?                          # optional dollar sign
        (?:\d{1,3}(?:,\d{3})*|\d+)   # digits with optional proper thousands commas
        (?:\.\d+)?                   # optional decimal part
        \s*$                         # optional spaces
    """,
    re.VERBOSE,
)

def parse_price(text):
    s = str(text)
    if not _PRICE_RE.match(s):
        raise ValueError(f"Invalid price format: {text!r}")
    s = s.strip()
    if s.startswith("$"):
        s = s[1:]
    s = s.replace(",", "")
    return float(s)



def format_currency(value):
    # Always 2 decimals, prefixed with $
    return "$" + f"{float(value):0.2f}"

def apply_discount(price, percent):
    """
    Reduce price by 'percent' (e.g., 10 means 10%).
    """
    if percent < 0:
        raise ValueError("percent must be >= 0")
    if percent > 100:
        raise ValueError("percent must be <= 100")
    
    return price - (price * (percent / 100))



def add_tax(price, rate=0.07):
    if rate < 0:
        raise ValueError("rate must be >= 0")
    return price * (1 + rate)

def bulk_total(prices, discount_percent=0, tax_rate=0.07):
    subtotal = 0.0
    for p in prices:
        subtotal += float(p)
    after_discount = apply_discount(subtotal, discount_percent)
    return add_tax(after_discount, tax_rate)

