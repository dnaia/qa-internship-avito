import pytest


def test_get_statistic_by_id_200(api, created_ad_with_teardown):
    """
    Проверка получения статистики по существующему id.

    Ожидаемый результат:
    - 200
    - Возвращается статистика с полями likes, viewCount, contacts
    """
    ad_id = created_ad_with_teardown

    r = api.get_stat_v1(ad_id)
    assert r.status_code == 200, r.text
    assert isinstance(r.json, list), r.text
    assert len(r.json) == 1, r.json

    stat = r.json[0]
    assert isinstance(stat, dict), stat
    assert {"likes", "viewCount", "contacts"}.issubset(stat.keys()), stat

    assert isinstance(stat["likes"], int)
    assert isinstance(stat["viewCount"], int)
    assert isinstance(stat["contacts"], int)

    assert stat["likes"] >= 0
    assert stat["viewCount"] >= 0
    assert stat["contacts"] >= 0


BAD_AD_IDS_400 = [
    pytest.param(None, id="ad_id_none"),
    pytest.param("incorrect", id="ad_id_incorrect"),
    pytest.param(1, id="ad_id_int"),
]


@pytest.mark.parametrize("ad_id", BAD_AD_IDS_400)
def test_get_statistic_with_incorrect_id_400(api, ad_id):
    """
    Проверка получения статистики по не существующему id.

    Ожидаемый результат:
    - 400
    - Возвращается ошибка с указанием неверного идентификатора
    """
    r = api.get_stat_v1(ad_id)
    assert r.status_code == 400, r.text
    assert isinstance(r.json, dict), r.text
    assert r.json.get("status") == "400", r.json
    assert "идентификатор объявления" in r.json["result"]["message"], r.json


def test_get_statistic_with_empty_id_404(api):
    """
    Проверка получения статистики по пустому id.

    Ожидаемый результат:
    - 404
    """
    r = api.get_stat_v1("")
    assert r.status_code == 404, r.text
    assert isinstance(r.json, dict), r.text
