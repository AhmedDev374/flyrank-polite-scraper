import time

import requests

from scraper.config import REQUEST_DELAY_SECONDS, USER_AGENT
from scraper.robots import RobotsChecker


class PoliteFetcher:
    """Fetches pages while behaving like a polite scraper:
    - checks robots.txt before every request
    - waits at least REQUEST_DELAY_SECONDS between requests
    - identifies itself with a descriptive User-Agent
    """

    def __init__(self, base_url: str):
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT})
        self.robots_checker = RobotsChecker(base_url, USER_AGENT)
        self._last_request_time = None

    def _respect_rate_limit(self):
        if self._last_request_time is not None:
            elapsed = time.time() - self._last_request_time
            wait_time = REQUEST_DELAY_SECONDS - elapsed
            if wait_time > 0:
                time.sleep(wait_time)

    def fetch(self, url: str):
        """Returns the page HTML, or None if robots.txt disallows the URL
        or the request fails."""
        if not self.robots_checker.can_fetch(url):
            print(f"Skipping (disallowed by robots.txt): {url}")
            return None

        self._respect_rate_limit()
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
        finally:
            self._last_request_time = time.time()

        return response.text
