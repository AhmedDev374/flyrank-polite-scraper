import csv
import os

from scraper.config import OUTPUT_DIR, OUTPUT_FILE

FIELDNAMES = [
    "url",
    "title",
    "price_gbp",
    "availability",
    "rating",
    "category",
    "description",
    "upc",
]


def save_records(records: list) -> str:
    """Saves cleaned records as structured rows in a CSV file and
    returns the path the data was written to."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for record in records:
            writer.writerow(record)

    return output_path
