import logging
from .fetcher import fetch_crypto_price
from .storage import save_price

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def run_pipeline() -> None:
    for coin in ["bitcoin", "ethereum", "solana"]:
        try:
            logging.info(f"Đang lấy dữ liệu cho {coin}...")
            record = fetch_crypto_price(coin_id=coin, currency="usd")
            save_price(record)
            logging.info(f"Đã lưu thành công: {record.coin_id} = ${record.price}")
        except Exception as e:
            logging.error(f"Lỗi khi xử lý {coin}: {e}")

if __name__ == "__main__":
    run_pipeline()