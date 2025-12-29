import copy

import pytest
from tests.utils.payload import deep_update
from tests.utils.assertions import assert_400


def test_create_item_ok_200(api, create_a_valid_ad):
    """
    Проверка успешного создания объявления с валидными данными.

    Ожидаемый результат:
    - 200
    - В ответе присутствует поле status с подтверждением создания объявления
    """
    r = api.create_item(create_a_valid_ad)
    assert r.status_code == 200, r.text
    assert isinstance(r.json, dict), r.text
    assert "status" in r.json
    assert "Сохранили объявление" in r.json["status"]


INVALID_CASES = [
    pytest.param({"sellerID": -1}, id="sellerID_minus",
                 marks=pytest.mark.xfail(reason="БАГ: сервис принимает отрицательный sellerID и возвращает 200")),
    pytest.param({"price": -1}, id="price_minus",
                 marks=pytest.mark.xfail(reason="БАГ: сервис принимает отрицательный price и возвращает 200")),
    pytest.param({"statistics": {"likes": -10}}, id="likes_minus",
                 marks=pytest.mark.xfail(reason="БАГ: сервис принимает отрицательные likes и возвращает 200")),
    pytest.param({"statistics": {"viewCount": -10}}, id="viewCount_minus",
                 marks=pytest.mark.xfail(reason="БАГ: сервис принимает отрицательные viewCount и возвращает 200")),
    pytest.param({"statistics": {"contacts": -10}}, id="contacts_minus",
                 marks=pytest.mark.xfail(reason="БАГ: сервис принимает отрицательные contacts и возвращает 200")),
    pytest.param({"name": ""}, id="name_empty"),
]


@pytest.mark.parametrize("patch", INVALID_CASES)
def test_create_item_invalid_values_400(api, create_a_valid_ad, patch):
    """
    Проверка обработки невалидных значений полей объявления.

    Ожидаемый результат:
    - 400
    - Объявление не создаётся
    """
    payload = copy.deepcopy(create_a_valid_ad)
    deep_update(payload, patch)

    r = api.create_item(payload)
    assert_400(r)


NONE_CASES = [
    pytest.param({"sellerID": None}, id="sellerID_none"),
    pytest.param({"name": None}, id="name_none"),
    pytest.param({"price": None}, id="price_none"),
    pytest.param({"statistics": {"likes": None}}, id="likes_none"),
    pytest.param({"statistics": {"viewCount": None}}, id="viewCount_none"),
    pytest.param({"statistics": {"contacts": None}}, id="contacts_none"),
]


@pytest.mark.parametrize("patch", NONE_CASES)
def test_create_item_none_values_400(api, create_a_valid_ad, patch):
    """
    Проверка обработки невалидных значений полей объявления.

    Ожидаемый результат:
    - 400
    - Объявление не создаётся
    """
    payload = copy.deepcopy(create_a_valid_ad)
    deep_update(payload, patch)

    r = api.create_item(payload)
    assert_400(r)


MISSING_KEYS = [
    pytest.param("sellerID", id="missing_sellerID"),
    pytest.param("name", id="missing_name"),
    pytest.param("price", id="missing_price"),
    pytest.param("statistics", id="missing_statistics"),
]


@pytest.mark.parametrize("key", MISSING_KEYS)
def test_create_item_missing_required_field_400(api, create_a_valid_ad, key):
    """
    Проверка обработки невалидных значений полей объявления.

    Ожидаемый результат:
    - 400
    - Объявление не создаётся
    """
    payload = copy.deepcopy(create_a_valid_ad)
    payload.pop(key, None)

    r = api.create_item(payload)
    assert_400(r)


@pytest.mark.parametrize(
    "key",
    [
        pytest.param("likes", id="missing_likes"),
        pytest.param("viewCount", id="missing_viewCount"),
        pytest.param("contacts", id="missing_contacts"),
    ],
)
def test_create_item_missing_statistics_field_400(api, create_a_valid_ad, key):
    """
    Проверка обработки невалидных значений полей объявления.

    Ожидаемый результат:
    - 400
    - Объявление не создаётся
    """
    payload = copy.deepcopy(create_a_valid_ad)
    payload["statistics"].pop(key, None)

    r = api.create_item(payload)
    assert_400(r)


TYPE_CASES = [
    pytest.param({"sellerID": "123"}, id="sellerID_str"),
    pytest.param({"price": "100"}, id="price_str"),
    pytest.param({"statistics": {"likes": "1"}}, id="likes_str"),
    pytest.param({"statistics": {"viewCount": "1"}}, id="viewCount_str"),
    pytest.param({"statistics": {"contacts": "1"}}, id="contacts_str"),
    pytest.param({"statistics": "oops"}, id="statistics_str_instead_of_obj"),
]


@pytest.mark.parametrize("patch", TYPE_CASES)
def test_create_item_type_errors_400(api, create_a_valid_ad, patch):
    """
    Проверка обработки невалидных значений полей объявления.

    Ожидаемый результат:
    - 400
    - Объявление не создаётся
    """
    payload = copy.deepcopy(create_a_valid_ad)
    deep_update(payload, patch)

    r = api.create_item(payload)
    assert_400(r)
