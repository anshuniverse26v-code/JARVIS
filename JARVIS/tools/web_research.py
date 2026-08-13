import requests
import trafilatura
from urllib.parse import quote


class WebResearchTool:

    def __init__(self, browser=None):
        self.browser = browser

        self.headers = {
            "User-Agent": (
                "JARVIS/1.0 "
                "(Educational Personal Assistant)"
            )
        }

    # ==================================================
    # READ WEB PAGE
    # ==================================================

    def read_page(self, url):

        try:

            response = requests.get(
                url,
                headers=self.headers,
                timeout=15
            )

            response.raise_for_status()

            text = trafilatura.extract(
                response.text,
                include_links=False,
                include_images=False,
                include_tables=True
            )

            if not text:
                return None

            return text[:12000]

        except Exception:

            return None

    # ==================================================
    # WIKIPEDIA SEARCH
    # ==================================================

    def wikipedia_search(self, query):

        try:

            api_url = (
                "https://en.wikipedia.org/w/api.php"
            )

            params = {
                "action": "query",
                "list": "search",
                "srsearch": query,
                "format": "json",
                "srlimit": 5
            }

            response = requests.get(
                api_url,
                params=params,
                headers=self.headers,
                timeout=15
            )

            response.raise_for_status()

            data = response.json()

            results = []

            for item in data[
                "query"
            ][
                "search"
            ]:

                title = item["title"]

                url = (
                    "https://en.wikipedia.org/wiki/"
                    + quote(
                        title.replace(
                            " ",
                            "_"
                        )
                    )
                )

                results.append({
                    "title": title,
                    "url": url,
                    "source": "Wikipedia"
                })

            return results

        except Exception:

            return []

    # ==================================================
    # DUCKDUCKGO INSTANT ANSWER
    # ==================================================

    def duckduckgo_answer(self, query):

        try:

            url = (
                "https://api.duckduckgo.com/"
                "?q="
                + quote(query)
                + "&format=json"
                + "&no_html=1"
                + "&skip_disambig=1"
            )

            response = requests.get(
                url,
                headers=self.headers,
                timeout=15
            )

            response.raise_for_status()

            data = response.json()

            answer = data.get(
                "AbstractText",
                ""
            )

            abstract_url = data.get(
                "AbstractURL",
                ""
            )

            heading = data.get(
                "Heading",
                ""
            )

            return {
                "heading": heading,
                "answer": answer,
                "url": abstract_url
            }

        except Exception:

            return {
                "heading": "",
                "answer": "",
                "url": ""
            }

    # ==================================================
    # RESEARCH
    # ==================================================

    def research(self, query):

        sources = []

        # --------------------------------------------------
        # 1. DuckDuckGo Instant Answer
        # --------------------------------------------------

        ddg = self.duckduckgo_answer(
            query
        )

        if ddg["answer"]:

            sources.append({
                "title": (
                    ddg["heading"]
                    or "DuckDuckGo Answer"
                ),
                "url": ddg["url"],
                "content": ddg["answer"],
                "source": "DuckDuckGo"
            })

        # --------------------------------------------------
        # 2. Wikipedia
        # --------------------------------------------------

        wiki_results = self.wikipedia_search(
            query
        )

        for result in wiki_results[:4]:

            content = self.read_page(
                result["url"]
            )

            if content:

                sources.append({
                    "title": result["title"],
                    "url": result["url"],
                    "content": content,
                    "source": "Wikipedia"
                })

            if len(sources) >= 5:
                break

        # --------------------------------------------------
        # FINAL RESULT
        # --------------------------------------------------

        if not sources:

            return {
                "success": False,
                "message": (
                    "I couldn't collect "
                    "research sources."
                ),
                "sources": []
            }

        return {
            "success": True,
            "query": query,
            "sources": sources
        }