import os
import random
import re
import copy
import pytest

from client.api_client import ApiClient
from tests.utils.extract_id import extract_id_from_status

UUID_RE = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
    re.I
)


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("BASE_URL", "https://qa-internship.avito.com").rstrip("/")


@pytest.fixture()
def create_a_valid_ad(unique_seller_id) -> dict:
    return {
        "sellerID": unique_seller_id,
        "name": f"test{unique_seller_id}",
        "price": random.randint(1, 100_000),
        "statistics": {"likes": random.randint(1, 30), "viewCount": random.randint(1, 30),
                       "contacts": random.randint(1, 30)},
    }


@pytest.fixture()
def created_ad_with_teardown(api, create_a_valid_ad):
    """
    Создаёт объявление перед тестом
    и удаляет его после теста.
    """
    r = api.create_item(create_a_valid_ad)
    assert r.status_code == 200, r.text
    assert "status" in r.json

    match = UUID_RE.search(r.json["status"])
    assert match, f"Не удалось извлечь id из status: {r.json}"

    ad_id = match.group()

    yield ad_id

    # teardown
    delete_resp = api.delete_item_v2(ad_id)
    assert delete_resp.status_code in (200, 404)


@pytest.fixture()
def ads_for_seller_with_teardown(api, create_a_valid_ad):
    """
    Создаёт 2 объявления для одного sellerID и удаляет их после теста.
    Возвращает: (seller_id, [ad_id1, ad_id2])
    """
    seller_id = random.randint(111111, 999999)

    created_ids = []
    for i in range(2):
        payload = copy.deepcopy(create_a_valid_ad)
        payload["sellerID"] = seller_id
        payload["name"] = f"seller-{seller_id}-{i}"

        r = api.create_item(payload)
        assert r.status_code == 200, r.text
        assert isinstance(r.json, dict), r.text
        assert "status" in r.json, r.json

        ad_id = extract_id_from_status(r.json["status"])
        created_ids.append(ad_id)

    yield seller_id, created_ids
    for ad_id in created_ids:
        d = api.delete_item_v2(ad_id)
        assert d.status_code in (200, 404)


@pytest.fixture()
def api(base_url) -> ApiClient:
    return ApiClient(base_url=base_url)


@pytest.fixture()
def unique_seller_id() -> int:
    # Диапазон из задания: 111111-999999
    return random.randint(111111, 999999)
