import sqlite3
import pytest
from pydantic import ValidationError
from src.pipeline.schemas import CryptoPrice
from src.pipeline.storage import save_price

def test_valid_crypto_price():
    record = CryptoPrice(coin_id="bitcoin", currency="usd", price=95000.5)
    assert record.price == 95000.5

def test_invalid_negative_price():
    with pytest.raises(ValidationError):
        CryptoPrice(coin_id="bitcoin", currency="usd", price=-100.0)

def test_save_price_to_temp_db(tmp_path):
    test_db = tmp_path / "test.db"
    record = CryptoPrice(coin_id="ethereum", currency="usd", price=3200.0)
    save_price(record, db_path=test_db)

    with sqlite3.connect(test_db) as conn:
        row = conn.execute("SELECT coin_id, price FROM crypto_prices").fetchone()
    assert row == ("ethereum", 3200.0)