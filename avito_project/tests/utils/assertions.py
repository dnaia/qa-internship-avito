def extract_error_message(body: dict) -> str:
    if isinstance(body.get("result"), dict):
        msg = body["result"].get("message")
        if isinstance(msg, str) and msg:
            return msg

    if isinstance(body.get("status"), str) and body["status"] != "400":
        return body["status"]

    return ""


def assert_400(r):
    assert r.status_code == 400, r.text
    assert isinstance(r.json, dict), r.text

    msg = extract_error_message(r.json)
    assert msg, f"Не удалось извлечь сообщение об ошибке из ответа: {r.json}"
