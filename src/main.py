from src.sample_scraper import FAKE_LIST_PAGE_HTML, UrlScraper, parse_pagination_from_html


def main() -> None:
    # 仮HTMLからページ数・1ページあたり件数を取得（実装の置き場所の例）
    meta = parse_pagination_from_html(https://video.dmm.co.jp/av/list/?sort=suggest)
    print(f"ページ数: {meta.total_pages} / 1ページあたり: {meta.items_per_page} 件")

    # 取得は従来どおり（練習用サイト）
    scraper = UrlScraper("https://quotes.toscrape.com/")
    for text in scraper.fetch():
        print(text)


if __name__ == "__main__":
    main()
