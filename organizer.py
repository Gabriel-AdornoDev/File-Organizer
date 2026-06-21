import os
import pathlib
from pathlib import Path
import shutil

extensions = {
    ".jpg": "Images",
    ".png": "Images",
    ".jpeg": "Images",
    ".pdf": "Documents",
    ".docx": "Documents",
    ".zip": "Zipped Archives",
    ".rar": "Zipped Archives",
    ".7z": "Zipped Archives",
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".exe": "Executables",
}
folder = Path.home() / "Downloads"

for item in folder.iterdir():
    if item.is_file():
        if item.suffix in extensions:
            folder_name = extensions[item.suffix]
            dest_folder = folder / folder_name
            dest_folder.mkdir(exist_ok=True)
            shutil.move(item, dest_folder)