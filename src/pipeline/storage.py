import sqlite3
from pathlib import Path
from .schemas import CryptoPrice

DB_PATH = Path("data/market_data.db")

def init_db(db_path: Path = DB_PATH) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS crypto_prices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                coin_id TEXT NOT NULL,
                currency TEXT NOT NULL,
                price REAL NOT NULL,
                fetched_at TEXT NOT NULL
            )
        """)

def save_price(record: CryptoPrice, db_path: Path = DB_PATH) -> None:
    init_db(db_path)
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "INSERT INTO crypto_prices (coin_id, currency, price, fetched_at) VALUES (?, ?, ?, ?)",
            (record.coin_id, record.currency, record.price, record.fetched_at.isoformat())
        )