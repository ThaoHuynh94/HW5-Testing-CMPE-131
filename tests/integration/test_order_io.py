# tests/unit/test_order_io.py
import pytest
from src.order_io import load_order, write_receipt
from src.pricing import format_currency, bulk_total

def test_load_order_skips_blank_and_parses(tmp_path):
    p = tmp_path / "order.csv"
    p.write_text("Apple,$1.00\n\nBanana,0.50\n", encoding="utf-8")
    items = load_order(p)
    assert items == [("Apple", 1.0), ("Banana", 0.5)]

def test_load_order_malformed_raises(tmp_path):
    p = tmp_path / "bad.csv"
    p.write_text("Not,Enough,Columns\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_order(p)

def test_write_receipt_writes_items_and_total(tmp_path):
    items = [("Apple", 1.0), ("Banana", 0.5)]
    out = tmp_path / "receipt.txt"
    write_receipt(out, items, discount_percent=10, tax_rate=0.1)
    text = out.read_text(encoding="utf-8")
    assert "Apple: " + format_currency(1.0) in text
    assert "Banana: " + format_currency(0.5) in text
    expected_total = bulk_total([1.0, 0.5], 10, 0.1)
    assert "TOTAL: " + format_currency(expected_total) in text
