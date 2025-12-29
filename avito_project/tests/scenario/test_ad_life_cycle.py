import copy
from tests.utils.extract_id import extract_id_from_status


def single(body):
    """Возвращает единственный объект из ответа-списка длиной 1."""
    assert isinstance(body, list), body
    assert len(body) == 1, body
    assert isinstance(body[0], dict), body
    return body[0]


def test_scenario_full_lifecycle(api, create_a_valid_ad):
    """
    Сценарий: полный жизненный цикл объявления.

    Ожидаемый результат:
    - Объявление успешно создаётся (HTTP 200)
    - Объявление доступно по id и отображается в списке продавца
    - Статистика по объявлению доступна (HTTP 200)
    - После удаления объявление становится недоступным (HTTP 400/404)
    """
    payload = copy.deepcopy(create_a_valid_ad)
    seller_id = payload["sellerID"]

    # CREATE
    created = api.create_item(payload)
    assert created.status_code == 200, created.text
    item_id = extract_id_from_status(created.json["status"])

    # GET ITEM
    r_item = api.get_item(item_id)
    assert r_item.status_code == 200, r_item.text
    item = single(r_item.json)
    assert item["id"] == item_id
    assert item["sellerId"] == seller_id

    # GET STAT
    r_stat = api.get_stat_v1(item_id)
    assert r_stat.status_code == 200, r_stat.text
    stat = single(r_stat.json)
    assert {"likes", "viewCount", "contacts"}.issubset(stat.keys())

    # GET BY SELLER
    r_seller = api.get_items_by_seller(seller_id)
    assert r_seller.status_code == 200, r_seller.text
    ids = {x.get("id") for x in r_seller.json}
    assert item_id in ids

    # DELETE
    d = api.delete_item_v2(item_id)
    assert d.status_code == 200, d.text

    # VERIFY DELETED
    after = api.get_item(item_id)
    assert after.status_code == 404
