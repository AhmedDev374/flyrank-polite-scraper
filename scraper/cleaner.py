import re

RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def clean_record(raw: dict) -> dict:
    """Cleans and normalizes a raw extracted record into its final,
    structured form (trimmed text, numeric price, numeric rating)."""
    title = raw["title"].strip()

    price_text = raw["price"].strip()
    price_match = re.search(r"[\d.]+", price_text)
    price_gbp = float(price_match.group()) if price_match else None

    availability = re.sub(r"\s+", " ", raw["availability"]).strip()

    rating = RATING_WORDS.get(raw["rating"].strip())

    description = re.sub(r"\s+", " ", raw["description"]).strip()

    return {
        "url": raw["url"].strip(),
        "title": title,
        "price_gbp": price_gbp,
        "availability": availability,
        "rating": rating,
        "category": raw["category"].strip(),
        "description": description,
        "upc": raw["upc"].strip(),
    }
