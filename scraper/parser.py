from urllib.parse import urljoin

from bs4 import BeautifulSoup


def parse_listing_page(html: str, page_url: str):
    """Parses a catalogue listing page and returns:
    - the list of product detail page URLs found on it
    - the URL of the next listing page, or None if there isn't one
    """
    soup = BeautifulSoup(html, "html.parser")

    product_urls = []
    for article in soup.select("article.product_pod"):
        link = article.select_one("h3 a")
        if link and link.get("href"):
            product_urls.append(urljoin(page_url, link["href"]))

    next_link = soup.select_one("li.next a")
    next_url = urljoin(page_url, next_link["href"]) if next_link and next_link.get("href") else None

    return product_urls, next_url


def parse_product_page(html: str, product_url: str) -> dict:
    """Extracts the useful fields from a single book's detail page."""
    soup = BeautifulSoup(html, "html.parser")

    title_tag = soup.select_one("div.product_main h1")
    title = title_tag.get_text() if title_tag else ""

    price_tag = soup.select_one("div.product_main p.price_color")
    price = price_tag.get_text() if price_tag else ""

    availability_tag = soup.select_one("div.product_main p.instock.availability")
    availability = availability_tag.get_text() if availability_tag else ""

    rating_tag = soup.select_one("div.product_main p.star-rating")
    rating_word = ""
    if rating_tag and len(rating_tag.get("class", [])) > 1:
        rating_word = rating_tag["class"][1]

    description_tag = soup.select_one("#product_description ~ p")
    description = description_tag.get_text() if description_tag else ""

    breadcrumb_links = soup.select("ul.breadcrumb li a")
    category = breadcrumb_links[-1].get_text() if breadcrumb_links else ""

    upc = ""
    info_table = soup.select_one("table.table.table-striped")
    if info_table:
        for row in info_table.select("tr"):
            header_cell = row.select_one("th")
            value_cell = row.select_one("td")
            if header_cell and value_cell and header_cell.get_text().strip() == "UPC":
                upc = value_cell.get_text()
                break

    return {
        "url": product_url,
        "title": title,
        "price": price,
        "availability": availability,
        "rating": rating_word,
        "category": category,
        "description": description,
        "upc": upc,
    }
