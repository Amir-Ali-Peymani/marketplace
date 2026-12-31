"""Shapes of the JSON the API sends (Pydantic validates and converts them)."""
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str
    price: Decimal  # sent as a string like "24.99" so no precision is lost
    stock: int
