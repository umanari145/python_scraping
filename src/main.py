import httpx
from bs4 import BeautifulSoup


def main() -> None:
    response = httpx.get("https://quotes.toscrape.com/")
    soup = BeautifulSoup(response.text, "lxml")

    for quote in soup.select("span.text"):
        print(quote.get_text())


if __name__ == "__main__":
    main()
