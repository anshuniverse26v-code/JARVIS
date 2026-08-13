from playwright.sync_api import sync_playwright
from urllib.parse import quote, urlparse, parse_qs, unquote


class BrowserSearch:

    def search(self, query):

        with sync_playwright() as p:

            browser = p.chromium.launch(
                headless=True
            )

            page = browser.new_page(
                viewport={
                    "width": 1366,
                    "height": 900
                },
                user_agent=(
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 "
                    "(KHTML, like Gecko) "
                    "Chrome/151.0 Safari/537.36"
                )
            )

            url = (
                "https://www.google.com/search?q="
                + quote(query)
            )

            page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=30000
            )

            page.wait_for_timeout(4000)

            results = []

            # Google organic results normally contain an H3
            # inside the clickable result link.
            result_links = page.locator("a").filter(
                has=page.locator("h3")
            )

            count = result_links.count()

            for i in range(count):

                link = result_links.nth(i)

                try:

                    title = link.locator(
                        "h3"
                    ).inner_text().strip()

                    href = link.get_attribute(
                        "href"
                    )

                    if not href:
                        continue

                    # Google sometimes uses:
                    # /url?q=https://example.com...
                    if href.startswith("/url?"):

                        parsed = urlparse(href)

                        params = parse_qs(
                            parsed.query
                        )

                        if "q" in params:

                            href = params["q"][0]

                    href = unquote(href)

                    if not href.startswith(
                        ("http://", "https://")
                    ):
                        continue

                    results.append({
                        "title": title,
                        "url": href
                    })

                except Exception:
                    continue

                if len(results) >= 10:
                    break

            # Capture visible Google page text too.
            page_text = page.locator(
                "body"
            ).inner_text()

            browser.close()

            return {
                "results": results,
                "page_text": page_text[:15000]
            }


if __name__ == "__main__":

    searcher = BrowserSearch()

    data = searcher.search(
        "Python 3.13 new features"
    )

    print("\n==============================")
    print("SEARCH RESULTS")
    print("==============================\n")

    if not data["results"]:

        print(
            "NO STRUCTURED RESULTS FOUND."
        )

    else:

        for i, result in enumerate(
            data["results"],
            start=1
        ):

            print(
                f"{i}. {result['title']}"
            )

            print(
                result["url"]
            )

            print()

    print("\n==============================")
    print("GOOGLE PAGE TEXT PREVIEW")
    print("==============================\n")

    print(
        data["page_text"][:5000]
    )