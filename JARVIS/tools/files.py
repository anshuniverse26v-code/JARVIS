import os
from pathlib import Path


class FileManager:

    def get_special_folder(self, folder_name):
        home = Path.home()

        folders = {
            "desktop": home / "Desktop",
            "downloads": home / "Downloads",
            "documents": home / "Documents",
            "pictures": home / "Pictures",
            "videos": home / "Videos",
            "music": home / "Music",
        }

        return folders.get(folder_name.lower())

    def list_folder(self, folder_name):
        folder = self.get_special_folder(folder_name)

        if folder is None:
            return f"I don't know the folder {folder_name}."

        if not folder.exists():
            return f"The {folder_name} folder does not exist."

        items = list(folder.iterdir())

        if not items:
            return f"{folder_name} is empty."

        result = [f"Contents of {folder_name}:"]

        for item in items[:30]:
            if item.is_dir():
                result.append(f"[FOLDER] {item.name}")
            else:
                result.append(f"[FILE] {item.name}")

        if len(items) > 30:
            result.append(f"...and {len(items) - 30} more items.")

        return "\n".join(result)

    def open_folder(self, folder_name):
        folder = self.get_special_folder(folder_name)

        if folder is None:
            return f"I don't know the folder {folder_name}."

        if not folder.exists():
            return f"The {folder_name} folder does not exist."

        try:
            os.startfile(folder)
            return f"Opening {folder_name}."
        except Exception as e:
            return f"I couldn't open {folder_name}: {e}"

    def create_folder(self, folder_name, parent="desktop"):
        parent_folder = self.get_special_folder(parent)

        if parent_folder is None:
            return f"I don't know the folder {parent}."

        new_folder = parent_folder / folder_name

        if new_folder.exists():
            return f"{folder_name} already exists."

        try:
            new_folder.mkdir(parents=False)
            return f"Created folder {folder_name} on {parent}."
        except Exception as e:
            return f"I couldn't create the folder: {e}"

    def create_file(self, file_name, parent="desktop"):
        parent_folder = self.get_special_folder(parent)

        if parent_folder is None:
            return f"I don't know the folder {parent}."

        new_file = parent_folder / file_name

        if new_file.exists():
            return f"{file_name} already exists."

        try:
            new_file.touch()
            return f"Created file {file_name} on {parent}."
        except Exception as e:
            return f"I couldn't create the file: {e}"

    def rename_item(self, old_name, new_name, parent="desktop"):
        parent_folder = self.get_special_folder(parent)

        if parent_folder is None:
            return f"I don't know the folder {parent}."

        old_path = parent_folder / old_name
        new_path = parent_folder / new_name

        if not old_path.exists():
            return f"I couldn't find {old_name}."

        if new_path.exists():
            return f"{new_name} already exists."

        try:
            old_path.rename(new_path)
            return f"Renamed {old_name} to {new_name}."
        except Exception as e:
            return f"I couldn't rename the item: {e}"