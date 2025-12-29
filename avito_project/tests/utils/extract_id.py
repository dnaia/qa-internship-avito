import re

UUID_RE = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
    re.I
)


def extract_id_from_status(status: str) -> str:
    m = UUID_RE.search(status)
    assert m, f"Не удалось извлечь id из status: {status}"
    return m.group()
