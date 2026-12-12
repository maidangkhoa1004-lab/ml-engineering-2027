import httpx
from .schemas import CryptoPrice

COINGECKO_URL = "https://api.coingecko.com/api/v3/simple/price"

def fetch_crypto_price(coin_id: str = "bitcoin", currency: str = "usd") -> CryptoPrice:
    params = {"ids": coin_id, "vs_currencies": currency}
    with httpx.Client(timeout=10.0) as client:
        response = client.get(COINGECKO_URL, params=params)
        response.raise_for_status()

    data = response.json()
    if coin_id not in data or currency not in data[coin_id]:
        raise ValueError(f"Thiếu dữ liệu cho {coin_id}/{currency}")

    return CryptoPrice(
        coin_id=coin_id,
        currency=currency,
        price=data[coin_id][currency]
    )