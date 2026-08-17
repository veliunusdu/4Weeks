from playwright.async_api import async_playwright

from app.schemas.offer import ScrapedOffer
from app.services.normalization import normalize_availability, parse_price


SOURCE = "dynamic_source"
CATEGORY = "laptop"
CURRENCY = "TRY"


async def parse_dynamic_source(file_url: str) -> list[ScrapedOffer]:
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(headless=True)

        try:
            page = await browser.new_page()
            await page.goto(file_url)
            await page.wait_for_selector(".offer-card", timeout=5000)

            cards = await page.locator(".offer-card").all()
            offers: list[ScrapedOffer] = []

            for card in cards:
                title = await card.locator(".title").inner_text()
                brand = await card.locator(".brand").inner_text()
                price_text = await card.locator(".price").inner_text()
                availability_text = await card.locator(".availability").inner_text()
                url = await card.locator("a.details").get_attribute("href")

                if url is None:
                    raise RuntimeError("dynamic_source parser could not find required field: href")

                offers.append(
                    ScrapedOffer(
                        source=SOURCE,
                        title=title.strip(),
                        brand=brand.strip(),
                        category=CATEGORY,
                        price=parse_price(price_text),
                        currency=CURRENCY,
                        availability=normalize_availability(availability_text),
                        url=url,
                    )
                )

            return offers

        finally:
            await browser.close()