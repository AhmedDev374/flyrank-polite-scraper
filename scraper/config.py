# Practice website being scraped.
BASE_URL = "https://books.toscrape.com/"
START_URL = "https://books.toscrape.com/catalogue/page-1.html"

# Identifies this scraper to the target site, as good scraping practice requires.
USER_AGENT = "FlyRankPoliteScraper/1.0 (+https://www.flyrank.com; contact: scraper@flyrank.com)"

# Minimum number of seconds to wait between requests (rate limiting).
REQUEST_DELAY_SECONDS = 2

# Number of catalogue listing pages to crawl, starting from START_URL.
# Set to None to crawl every listing page on the site.
MAX_PAGES = 3

# Where the cleaned, structured records are written.
OUTPUT_DIR = "data"
OUTPUT_FILE = "books.csv"
