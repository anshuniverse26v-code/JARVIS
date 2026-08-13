import subprocess
from urllib.parse import quote


class BrowserTool:

    CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    PROFILE = "Profile 10"

    def open_url(self, url):

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        try:
            subprocess.Popen([
                self.CHROME_PATH,
                f"--profile-directory={self.PROFILE}",
                url
            ])

            return f"Opening {url}."

        except Exception as e:
            return f"I couldn't open the website: {e}"

    def open_website(self, website):

        websites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "github": "https://github.com",
            "wikipedia": "https://www.wikipedia.org",
            "reddit": "https://www.reddit.com",
            "gmail": "https://mail.google.com",
        }

        key = website.lower().strip()

        if key in websites:
            return self.open_url(websites[key])

        return self.open_url(key)

    def google_search(self, query):

        query = query.strip()

        if not query:
            return "I need something to search for."

        url = (
            "https://www.google.com/search?q="
            + quote(query)
        )

        return self.open_url(url)

    def youtube_search(self, query):

        query = query.strip()

        if not query:
            return "I need something to search for on YouTube."

        url = (
            "https://www.youtube.com/results?search_query="
            + quote(query)
        )

        return self.open_url(url)