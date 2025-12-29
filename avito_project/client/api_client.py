from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional
import requests


@dataclass
class ApiResponse:
    status_code: int
    json: Optional[Any]
    text: str


class ApiClient:
    def __init__(self, base_url: str, timeout: int = 15):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    def request(self, method: str, path: str, **kwargs) -> ApiResponse:
        url = f"{self.base_url}{path}"
        r = self.session.request(method, url, timeout=self.timeout, **kwargs)
        try:
            data = r.json()
        except Exception:
            data = None
        return ApiResponse(status_code=r.status_code, json=data, text=r.text)

    def create_item(self, payload: dict) -> ApiResponse:
        return self.request("POST", "/api/1/item", json=payload)

    def get_item(self, item_id: str) -> ApiResponse:
        return self.request("GET", f"/api/1/item/{item_id}")

    def get_items_by_seller(self, seller_id: int) -> ApiResponse:
        return self.request("GET", f"/api/1/{seller_id}/item")

    def get_stat_v1(self, item_id: str) -> ApiResponse:
        return self.request("GET", f"/api/1/statistic/{item_id}")

    def get_stat_v2(self, item_id: str) -> ApiResponse:
        return self.request("GET", f"/api/2/statistic/{item_id}")

    def delete_item_v2(self, item_id: str) -> ApiResponse:
        return self.request("DELETE", f"/api/2/item/{item_id}")
