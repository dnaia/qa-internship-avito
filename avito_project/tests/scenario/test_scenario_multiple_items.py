def test_scenario_two_items_for_same_seller(api, ads_for_seller_with_teardown):
    """
    Сценарий: у одного продавца создано несколько объявлений.

    Ожидаемый результат:
    - HTTP 200 при запросе объявлений продавца
    - В списке присутствуют все созданные объявления
    """
    seller_id, created_ids = ads_for_seller_with_teardown

    r = api.get_items_by_seller(seller_id)
    assert r.status_code == 200, r.text
    assert isinstance(r.json, list), r.text

    ids = {x.get("id") for x in r.json if isinstance(x, dict)}
    for ad_id in created_ids:
        assert ad_id in ids


def test_scenario_delete_one_of_two_items(api, ads_for_seller_with_teardown):
    """
    Сценарий: удаление одного объявления из нескольких у одного продавца.

    Ожидаемый результат:
    - Удаляемое объявление недоступно
    - Остальные объявления продавца остаются доступными
    """
    seller_id, created_ids = ads_for_seller_with_teardown
    first_id, second_id = created_ids

    d = api.delete_item_v2(first_id)
    assert d.status_code == 200, d.text

    r = api.get_items_by_seller(seller_id)
    assert r.status_code == 200, r.text
    ids = {x.get("id") for x in r.json if isinstance(x, dict)}

    assert first_id not in ids
    assert second_id in ids
