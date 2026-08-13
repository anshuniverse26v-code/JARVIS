import subprocess
import json
import re


class ApplicationManager:

    def __init__(self):
        self.applications = self.discover_applications()

    def discover_applications(self):
        command = [
            "powershell",
            "-NoProfile",
            "-Command",
            "Get-StartApps | Select-Object Name, AppID | ConvertTo-Json -Compress"
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )

        if result.returncode != 0:
            return []

        output = result.stdout.strip()

        if not output:
            return []

        try:
            data = json.loads(output)

            if isinstance(data, dict):
                data = [data]

            return data

        except json.JSONDecodeError:
            return []

    def normalize(self, text):
        text = text.lower()
        text = re.sub(r"[^a-z0-9]+", " ", text)
        return " ".join(text.split())

    def find_application(self, requested_name):

        requested = self.normalize(requested_name)

        if not requested:
            return None

        best_match = None
        best_score = 0

        for app in self.applications:

            name = app.get("Name", "")
            app_id = app.get("AppID", "")

            normalized_name = self.normalize(name)

            if not normalized_name or not app_id:
                continue

            # Exact match
            if requested == normalized_name:
                return app

            score = 0

            # Requested name contained in application name
            if requested in normalized_name:
                score = 80

            # Application name contained in requested name
            elif normalized_name in requested:
                score = 70

            # Word matching
            else:
                requested_words = set(requested.split())
                app_words = set(normalized_name.split())

                common_words = requested_words & app_words

                if common_words:
                    score = 50 + (len(common_words) * 10)

            if score > best_score:
                best_score = score
                best_match = app

        # Don't launch a weak/random match
        if best_score < 70:
            return None

        return best_match

    def open_application(self, requested_name):

        app = self.find_application(requested_name)

        if app is None:
            return (
                f"I couldn't find an application named "
                f"{requested_name}."
            )

        name = app["Name"]
        app_id = app["AppID"]

        try:

            subprocess.Popen(
                [
                    "explorer.exe",
                    f"shell:AppsFolder\\{app_id}"
                ]
            )

            return f"Opening {name}."

        except Exception as e:

            return f"I couldn't open {name}: {e}"