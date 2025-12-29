import pytest


def test_get_item_200(api, created_ad_with_teardown):
    """
    Проверка получения объявления по id.

    Ожидаемый результат:
    - 200
    - id объявления соответствует запрошенному
    """
    ad_id = created_ad_with_teardown

    r = api.get_item(ad_id)
    assert r.status_code == 200, r.text
    assert isinstance(r.json, list), r.text
    assert len(r.json) == 1, r.json

    item = r.json[0]
    assert isinstance(item, dict), item

    assert "id" in item
    assert item["id"] == ad_id

    assert "sellerId" in item
    assert isinstance(item["sellerId"], int)

    assert "name" in item
    assert isinstance(item["name"], str)
    assert item["name"]  # не пустое

    assert "price" in item
    assert isinstance(item["price"], int)

    assert "createdAt" in item
    assert isinstance(item["createdAt"], str)
    assert item["createdAt"]  # строка не пустая

    assert "statistics" in item
    stats = item["statistics"]
    assert isinstance(stats, dict)

    assert {"likes", "viewCount", "contacts"}.issubset(stats.keys()), stats
    assert isinstance(stats["likes"], int)
    assert isinstance(stats["viewCount"], int)
    assert isinstance(stats["contacts"], int)


BAD_AD_IDS_400 = [
    pytest.param(None, id="ad_id_none"),
    pytest.param("incorrect", id="ad_id_incorrect"),
    pytest.param(1, id="ad_id_int"),
]


@pytest.mark.parametrize("ad_id", BAD_AD_IDS_400)
def test_get_item_with_incorrect_id_400(api, ad_id):
    """
    Проверка обработки некорректного идентификатора объявления.

    Ожидаемый результат:
    - 400
    - Возвращается сообщение об ошибке
    """
    r = api.get_item(ad_id)
    assert r.status_code == 400, r.text
    assert isinstance(r.json, dict), r.text
    assert r.json.get("status") == "400", r.json


def test_get_item_with_empty_id_404(api):
    """
    Проверка обработки пустого идентификатора объявления.

    Ожидаемый результат:
    - 404
    - Возвращается сообщение об ошибке
    """
    r = api.get_item("")
    assert r.status_code == 404, r.text
    assert isinstance(r.json, dict), r.text
