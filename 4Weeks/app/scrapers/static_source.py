from bs4 import BeautifulSoup
from bs4.element import Tag

from app.schemas.offer import ScrapedOffer
from app.scrapers.errors import ParserError
from app.services.normalization import normalize_availability, parse_price


SOURCE = "static_source"
CATEGORY = "laptop"
CURRENCY = "TRY"


def parse_static_source(html: str) -> list[ScrapedOffer]:
    soup = BeautifulSoup(html, "html.parser")
    cards = soup.select(".offer-card")

    return [_parse_card(card) for card in cards]


def _parse_card(card: Tag) -> ScrapedOffer:
    title = _text(card, ".title")
    brand = _text(card, ".brand")
    price_text = _text(card, ".price")
    availability_text = _text(card, ".availability")
    url = _href(card, "a.details")

    return ScrapedOffer(
        source=SOURCE,
        title=title,
        brand=brand,
        category=CATEGORY,
        price=parse_price(price_text),
        currency=CURRENCY,
        availability=normalize_availability(availability_text),
        url=url,
    )


def _text(card: Tag, selector: str) -> str:
    element = card.select_one(selector)

    if element is None:
        raise ParserError(SOURCE, selector)

    return element.get_text(strip=True)


def _href(card: Tag, selector: str) -> str:
    element = card.select_one(selector)

    if element is None:
        raise ParserError(SOURCE, selector)

    href = element.get("href")

    if not href:
        raise ParserError(SOURCE, "href")

    return str(href)