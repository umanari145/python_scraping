"""URL のページから、CSS セレクタで指定した要素のテキストを取り出す。"""

from __future__ import annotations

from urllib.parse import urljoin

import httpx
from bs4 import BeautifulSoup


class UrlScraper:
    """GET して HTML をパースし、selector に一致する要素のテキストを返す。"""

    def __init__(self, url: str, selector: str = "span.text") -> None:
        self._url = url
        self._selector = selector

    def fetch(self) -> list[str]:
        response = httpx.get(self._url)

        meta = parse_pagination_from_html(response.text)

        soup = BeautifulSoup(response.text, "lxml")

        texts: list[str] = []
        for element in soup.select(self._selector):
            text = element.get_text(strip=True)
            texts.append(text)
        return texts


def parse_pagination_from_html(html: str) -> PaginationMeta:
    soup = BeautifulSoup(html, "lxml")
    pagination = soup.select_one("ul.pagination")
    if pagination is None:
        return PaginationMeta(total_pages=1, items_per_page=10)
    total_pages = len(pagination.select("li"))
    return PaginationMeta(total_pages=total_pages, items_per_page=10)