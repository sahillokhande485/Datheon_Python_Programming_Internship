
# ==========================================
# Automated File Organizer
# File: config.py
# Description: File extension categories
# ==========================================

from pathlib import Path

# Main project directory
BASE_DIR = Path(__file__).resolve().parent

# Folder to organize (testing folder)
SOURCE_FOLDER = BASE_DIR / "test_files"

# Log directory
LOG_FOLDER = BASE_DIR / "logs"

# Log file
LOG_FILE = LOG_FOLDER / "organizer.log"

# File extension mapping
FILE_CATEGORIES = {
    # Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".ppt": "Documents",
    ".pptx": "Documents",
    ".xls": "Documents",
    ".xlsx": "Documents",
    ".csv": "Documents",

    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".webp": "Images",

    # Videos
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",
    ".mov": "Videos",
    ".wmv": "Videos",

    # Audio
    ".mp3": "Audio",
    ".wav": "Audio",
    ".aac": "Audio",
    ".flac": "Audio",

    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",

    # Programming files
    ".py": "Code",
    ".java": "Code",
    ".c": "Code",
    ".cpp": "Code",
    ".js": "Code",
    ".html": "Code",
    ".css": "Code",
    ".php": "Code",
    ".sql": "Code"
}

# Folder for files with unknown extensions
UNKNOWN_CATEGORY = "Others"
