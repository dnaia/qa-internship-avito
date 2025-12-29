import pytest


def test_get_items_by_seller_200(api, ads_for_seller_with_teardown):
    """
    Проверка получения списка объявлений по sellerID.

    Ожидаемый результат:
    - 200
    - В ответе присутствуют все созданные объявления продавца
    """
    seller_id, created_ids = ads_for_seller_with_teardown

    r = api.get_items_by_seller(seller_id)
    assert r.status_code == 200, r.text
    assert isinstance(r.json, list), r.text

    ids = {x.get("id") for x in r.json if isinstance(x, dict)}
    for ad_id in created_ids:
        assert ad_id in ids


BAD_SELLER_IDS_400 = [
    pytest.param(None, id="sellerID_none"),
    pytest.param("incorrect_sellerID", id="sellerID_incorrect"),
]


@pytest.mark.parametrize("seller_id", BAD_SELLER_IDS_400)
def test_get_items_by_seller_incorrect_id_400(api, seller_id):
    """
    Проверка получения списка объявлений с некорректным sellerID.

    Ожидаемый результат:
    - 400
    - В ответе присутствует сообщение
    """
    r = api.get_items_by_seller(seller_id)
    assert r.status_code == 400, r.text
    assert isinstance(r.json, dict), r.text
    assert r.json.get("status") == "400", r.json
    assert isinstance(r.json.get("result"), dict), r.json
    assert "message" in r.json["result"], r.json


BAD_SELLER_IDS_XFAIL = [
    pytest.param(
        "",
        marks=pytest.mark.xfail(reason="БАГ: пустой sellerID принимается сервисом и возвращает 200"),
        id="sellerID_empty",
    ),
    pytest.param(
        1,
        marks=pytest.mark.xfail(reason="БАГ: sellerID с типом int принимается сервисом и возвращает 200"),
        id="sellerID_int",
    ),
]


@pytest.mark.parametrize("seller_id", BAD_SELLER_IDS_XFAIL)
def test_get_items_by_seller_should_validate_id_400(api, seller_id):
    """
    Проверка получения списка объявлений с пустым sellerID и неверным типом данных.

    Ожидаемый результат:
    - 400
    """
    r = api.get_items_by_seller(seller_id)
    assert r.status_code == 400, r.text


def test_get_items_by_seller_response_schema(api, ads_for_seller_with_teardown):
    """
     Проверка структуры ответа при получении объявлений по sellerID.

     Ожидаемый результат:
     - 200
     - Каждый объект содержит обязательные поля: id, sellerId, name, price
     """
    seller_id, _ = ads_for_seller_with_teardown

    r = api.get_items_by_seller(seller_id)
    assert r.status_code == 200, r.text
    assert isinstance(r.json, list), r.text

    if r.json:
        item = r.json[0]
        assert isinstance(item, dict), item
        assert {"id", "sellerId", "name", "price"}.issubset(item.keys()), item
