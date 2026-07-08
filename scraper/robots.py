from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser


class RobotsChecker:
    """Reads the target site's robots.txt and decides whether a given
    URL may be fetched by this scraper's User-Agent."""

    def __init__(self, base_url: str, user_agent: str):
        self.user_agent = user_agent
        self.parser = RobotFileParser()
        self.parser.set_url(urljoin(base_url, "/robots.txt"))
        try:
            self.parser.read()
        except Exception:
            # If robots.txt can't be fetched at all (e.g. network error),
            # RobotFileParser has no rules loaded and defaults to denying
            # every URL. That's a deliberate fail-closed, conservative
            # choice: if we can't confirm what's allowed, we don't scrape.
            # A normal 404 response (no robots.txt present) is handled
            # by RobotFileParser itself and correctly results in
            # everything being allowed.
            pass

    def can_fetch(self, url: str) -> bool:
        return self.parser.can_fetch(self.user_agent, url)
