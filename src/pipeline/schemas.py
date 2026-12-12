from datetime import datetime, timezone
from pydantic import BaseModel, Field

class CryptoPrice(BaseModel):
    coin_id: str = Field(..., min_length=1)
    currency: str = Field(..., min_length=3, max_length=5)
    price: float = Field(..., gt=0, description="Giá phải lớn hơn 0")
    fetched_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))