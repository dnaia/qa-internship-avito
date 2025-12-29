import pytest


def test_delete_ad_200(api, created_ad_with_teardown):
    """
    Проверка успешного удаления объявления по id.

    Ожидаемый результат:
    - 200
    - Объявление становится недоступным
    """
    ad_id = created_ad_with_teardown

    r = api.delete_item_v2(ad_id)
    assert r.status_code == 200, r.text

    r2 = api.get_item(ad_id)
    assert r2.status_code == 404


BAD_AD_IDS_400 = [
    pytest.param(None, id="ad_id_none"),
    pytest.param("incorrect", id="ad_id_incorrect"),
    pytest.param(1, id="ad_id_int"),
]


@pytest.mark.parametrize("ad_id", BAD_AD_IDS_400)
def test_delete_ad_with_incorrect_id_400(api, ad_id):
    """
    Проверка удаления объявления по невалидному id.

    Ожидаемый результат:
    - 400
    - Объявление не удаляется
    """
    r = api.delete_item_v2(ad_id)
    assert r.status_code == 400, r.text
    assert isinstance(r.json, dict), r.text
    assert r.json.get("status") == "400", r.json
    assert "result" in r.json and "message" in r.json["result"], r.json


def test_delete_ad_with_empty_id_404(api):
    """
    Проверка удаления объявления по пустому id.

    Ожидаемый результат:
    - 404
    """
    r = api.delete_item_v2("")
    assert r.status_code == 404, r.text
    assert isinstance(r.json, dict), r.text


def test_second_delete_ad_404(api, created_ad_with_teardown):
    """
    Попытка повторного удаления объявления по id.

    Ожидаемый результат:
    - 404
    - Объявление становится недоступным
    """
    ad_id = created_ad_with_teardown

    r = api.delete_item_v2(ad_id)
    assert r.status_code == 200, r.text

    r2 = api.get_item(ad_id)
    assert r2.status_code == 404

    r = api.delete_item_v2(ad_id)
    assert r.status_code == 404, r.text
