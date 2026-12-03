from pathlib import Path

FILE_CATEGORIES = {
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".csv", ".pptx", ".ppt", ".md", ".rtf"],
    "Images": [".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg", ".heic", ".bmp", ".tiff", ".ico"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Installers": [".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".iso", ".appimage"],
    "Audio": [".mp3", ".wav", ".m4a", ".flac", ".aac", ".ogg"],
    "Video": [".mp4", ".mov", ".mkv", ".avi", ".webm", ".wmv"],
    "Code & Data": [".py", ".js", ".ts", ".json", ".html", ".css", ".sql", ".xml", ".yaml", ".yml"]
}

downloads_dir = Path.home().joinpath("Downloads")

# iterate through files
for item in downloads_dir.iterdir():
    # skip if directory
    if item.is_dir():
        continue

    # default to "other" if file ext not found
    destination = downloads_dir / "Other" / item.name

    for category, extensions in FILE_CATEGORIES.items():
        if item.suffix in extensions:
            destination = downloads_dir / category / item.name
            break

    destination.parent.mkdir(parents=True, exist_ok=True)
    item.replace(destination)
