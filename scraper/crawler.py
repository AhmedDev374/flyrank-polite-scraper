from scraper.cleaner import clean_record
from scraper.config import BASE_URL, MAX_PAGES, START_URL
from scraper.fetcher import PoliteFetcher
from scraper.parser import parse_listing_page, parse_product_page
from scraper.storage import save_records


def run():
    fetcher = PoliteFetcher(BASE_URL)

    # Step 1: collect page from the site's catalogue, following pagination,
    # to discover the individual product pages to scrape.
    product_urls = []
    current_url = START_URL
    pages_crawled = 0

    while current_url and (MAX_PAGES is None or pages_crawled < MAX_PAGES):
        print(f"Fetching listing page: {current_url}")
        html = fetcher.fetch(current_url)
        pages_crawled += 1

        if html is None:
            break

        urls_on_page, next_url = parse_listing_page(html, current_url)
        product_urls.extend(urls_on_page)
        current_url = next_url

    print(f"Found {len(product_urls)} product page(s) across {pages_crawled} listing page(s).")

    # Step 2: fetch each product page, parse it, extract the useful fields,
    # clean the extracted data, and collect the resulting records.
    records = []
    for product_url in product_urls:
        print(f"Fetching product page: {product_url}")
        html = fetcher.fetch(product_url)
        if html is None:
            continue

        raw_record = parse_product_page(html, product_url)
        cleaned_record = clean_record(raw_record)
        records.append(cleaned_record)

    # Step 3: save the cleaned data as structured records.
    output_path = save_records(records)
    print(f"Saved {len(records)} record(s) to {output_path}")


if __name__ == "__main__":
    run()
