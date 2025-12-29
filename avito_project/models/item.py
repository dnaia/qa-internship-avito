from __future__ import annotations

from pydantic import BaseModel
from typing import Optional


class Statistics(BaseModel):
    likes: int
    viewCount: int
    contacts: int


class Item(BaseModel):
    id: str
    sellerId: int
    name: str
    price: int
    createdAt: Optional[str] = None
    statistics: Optional[Statistics] = None
