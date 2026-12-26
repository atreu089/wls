import os
import sys
import ctypes
import argparse
from datetime import datetime
from pathlib import Path

import os
from pathlib import Path

os.system("")

BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
RESET = "\033[0m"

EXEC_EXTS = {".exe", ".bat", ".cmd", ".ps1", ".msi"}
ARCHIVE_EXTS = {".zip", ".7z", ".rar", ".tar", ".gz", ".iso"}

CODE_EXTS = {
    ".py",
    ".js",
    ".ts",
    ".html",
    ".css",
    ".cpp",
    ".cs",
    ".json",
    ".md",
    ".pyw",
    ".java",
    ".rb",
    ".php",
    ".go",
}

MEDIA_EXTS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".mp4",
    ".mp3",
    ".mkv",
    ".avi",
    ".mov",
    ".wav",
}


current_folder = Path(".")
items = sorted(current_folder.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))

for item in items:
    if item.is_dir():
        print(f"{BLUE}{item.name}/{RESET}")
        continue

    ext = item.suffix.lower()
    if ext in EXEC_EXTS:
        color = GREEN
    elif ext in ARCHIVE_EXTS:
        color = YELLOW
    elif ext in CODE_EXTS:
        color = CYAN
    elif ext in MEDIA_EXTS:
        color = MAGENTA
    else:
        color = ""

    print(f"{color}{item.name}{RESET}")
