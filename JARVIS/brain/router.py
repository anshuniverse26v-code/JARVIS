from tools.apps import ApplicationManager
from tools.files import FileManager
from tools.browser import BrowserTool
from tools.registry import ToolRegistry
from tools.web_research import WebResearchTool


class IntentRouter:

    def __init__(self, registry, brain):

        self.registry = registry
        self.brain = brain

        self.app_manager = ApplicationManager()
        self.file_manager = FileManager()
        self.browser = BrowserTool()
        self.web_research = WebResearchTool(self.browser)

        self.registry.register("apps", self.app_manager)
        self.registry.register("files", self.file_manager)
        self.registry.register("browser", self.browser)
        self.registry.register("web_research", self.web_research)

    def route(self, user_input):

        command = user_input.lower().strip()

        browser = self.registry.get("browser")
        files = self.registry.get("files")
        apps = self.registry.get("apps")

        # ==================================================
        # WEB READER
        # ==================================================

        web_research = self.registry.get("web_research")

        if command.startswith("read "):

            url = command[len("read "):].strip()

            if url:
                return web_research.read_page(url)

            return "Please provide a webpage URL to read."

        # ==================================================
        # BROWSER
        # ==================================================

        website_names = [
            "youtube",
            "google",
            "github",
            "wikipedia",
            "reddit",
            "gmail"
        ]

        # --------------------------------------------------
        # YouTube Search
        # --------------------------------------------------

        if "youtube" in command and "search" in command:

            query = command.split("youtube", 1)[1]

            query = query.replace("par", "")
            query = query.replace("search karo", "")
            query = query.replace("search kar", "")
            query = query.replace("search", "")

            query = query.strip()

            if query:
                return browser.youtube_search(query)

        # --------------------------------------------------
        # Google Search
        # --------------------------------------------------

        if "google" in command and "search" in command:

            query = command.split("google", 1)[1]

            query = query.replace("par", "")
            query = query.replace("search karo", "")
            query = query.replace("search kar", "")
            query = query.replace("search", "")

            query = query.strip()

            if query:
                return browser.google_search(query)

        # --------------------------------------------------
        # Generic Search
        # --------------------------------------------------

        if command.startswith("search "):

            query = command[7:].strip()

            if query:
                return browser.google_search(query)

        # --------------------------------------------------
        # Website Opening
        # --------------------------------------------------

        browser_open_words = [
            "open",
            "khol",
            "kholo",
            "khol do"
        ]

        for website in website_names:

            if website not in command:
                continue

            for word in browser_open_words:

                if word in command:

                    return browser.open_website(website)

        # --------------------------------------------------
        # Direct URL
        # --------------------------------------------------

        if (
            "http://" in command
            or "https://" in command
            or ".com" in command
            or ".org" in command
            or ".net" in command
        ):

            for word in command.split():

                word = word.strip(".,!?")

                if (
                    word.startswith("http://")
                    or word.startswith("https://")
                    or ".com" in word
                    or ".org" in word
                    or ".net" in word
                ):

                    return browser.open_url(word)

        # ==================================================
        # FILE SYSTEM
        # ==================================================

        folder_names = [
            "desktop",
            "downloads",
            "documents",
            "pictures",
            "videos",
            "music"
        ]

        # --------------------------------------------------
        # List folder
        # --------------------------------------------------

        if (
            "kya hai" in command
            or "kya kya hai" in command
            or "dikhao" in command
            or "list" in command
        ):

            for folder in folder_names:

                if folder in command:
                    return files.list_folder(folder)

        # --------------------------------------------------
        # Open folder
        # --------------------------------------------------

        if (
            "khol" in command
            or "kholo" in command
            or "open" in command
        ):

            for folder in folder_names:

                if folder in command:
                    return files.open_folder(folder)

        # --------------------------------------------------
        # Create folder
        # --------------------------------------------------

        if (
            "folder banao" in command
            or "folder bana" in command
            or "create folder" in command
        ):

            folder_name = None

            if "folder banao" in command:

                folder_name = command.split(
                    "folder banao", 1
                )[0].strip()

            elif "folder bana" in command:

                folder_name = command.split(
                    "folder bana", 1
                )[0].strip()

            elif "create folder" in command:

                folder_name = command.split(
                    "create folder", 1
                )[1].strip()

            if folder_name:

                folder_name = folder_name.replace(
                    "desktop par",
                    ""
                ).strip()

                return files.create_folder(
                    folder_name,
                    "desktop"
                )

        # --------------------------------------------------
        # Create file
        # --------------------------------------------------

        if (
            "file banao" in command
            or "file bana" in command
            or "create file" in command
        ):

            file_name = None

            if "file banao" in command:

                file_name = command.split(
                    "file banao", 1
                )[0].strip()

            elif "file bana" in command:

                file_name = command.split(
                    "file bana", 1
                )[0].strip()

            elif "create file" in command:

                file_name = command.split(
                    "create file", 1
                )[1].strip()

            if file_name:

                return files.create_file(
                    file_name,
                    "desktop"
                )

        # --------------------------------------------------
        # Rename
        # --------------------------------------------------

        if "rename" in command:

            parts = command.split(
                "rename",
                1
            )[1].strip()

            if " to " in parts:

                old_name, new_name = parts.split(
                    " to ",
                    1
                )

                return files.rename_item(
                    old_name.strip(),
                    new_name.strip(),
                    "desktop"
                )

        # ==================================================
        # WEB RESEARCH
        # ==================================================

        web_research = self.registry.get(
            "web_research"
        )

        if command.startswith("research "):

            query = command[
                len("research "):
            ].strip()

            if not query:

                return "What should I research?"

            research_data = web_research.research(
                query
            )

            if not research_data.get(
                "success",
                False
            ):

                return research_data.get(
                    "message",
                    "Research failed."
                )

            return self.brain.research_answer(
                query,
                research_data
            )

        # ==================================================
        # APPLICATIONS
        # ==================================================

        open_words = [
            "khol do",
            "kholo",
            "khol",
            "open",
            "launch",
            "start"
        ]

        app_name = None

        for word in open_words:

            if word not in command:
                continue

            parts = command.split(
                word,
                1
            )

            before = parts[0].strip()
            after = parts[1].strip()

            if before:
                app_name = before
            else:
                app_name = after

            break

        if app_name:

            unwanted_words = [
                "jarvis",
                "please",
                "zara",
                "mera",
                "meri",
                "the",
                "my"
            ]

            words = app_name.split()

            words = [
                word
                for word in words
                if word not in unwanted_words
            ]

            app_name = " ".join(words).strip()

            if app_name:

                return apps.open_application(
                    app_name
                )

        # ==================================================
        # NO MATCH
        # ==================================================

        return None