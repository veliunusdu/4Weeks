from decimal import Decimal
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


def normalize_title(value: str) -> str:
    return " ".join(value.strip().lower().split())


def parse_price(value: str) -> Decimal:
    cleaned = value.replace("TL", "").replace("₺", "").strip()
    cleaned = cleaned.replace(".", "").replace(",", ".")
    return Decimal(cleaned)


def normalize_url(value: str) -> str:
    parts = urlsplit(value.strip())

    query = [
        (key, val)
        for key, val in parse_qsl(parts.query)
        if not key.startswith("utm_")
    ]

    return urlunsplit(
        (
            parts.scheme,
            parts.netloc,
            parts.path.rstrip("/"),
            urlencode(query),
            "",
        )
    )


def normalize_availability(value: str) -> str:
    text = " ".join(value.strip().lower().split())

    if "stokta" in text or "available" in text:
        return "in_stock"

    if "tükendi" in text or "out of stock" in text:
        return "out_of_stock"

    return "unknown"