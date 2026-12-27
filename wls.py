import argparse
import ctypes
import os
import sys
from datetime import datetime
from pathlib import Path

os.system("")

# colors
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
WHITE = "\033[97m"
RESET = "\033[0m"

# extension sets
EXEC_EXTS = {
    ".exe",
    ".bat",
    ".cmd",
    ".ps1",
    ".msi",
    ".vbs",
    ".wsf",
    ".com",
    ".scr",
    ".jar",
    ".appinstaller",
    ".msix",
}

ARCHIVE_EXTS = {
    ".zip",
    ".7z",
    ".rar",
    ".tar",
    ".gz",
    ".bz2",
    ".xz",
    ".iso",
    ".img",
    ".cab",
    ".tgz",
}

DOC_EXTS = {
    ".pdf",
    ".doc",
    ".docx",
    ".xls",
    ".xlsx",
    ".ppt",
    ".pptx",
    ".csv",
    ".txt",
    ".rtf",
    ".odt",
    ".ods",
    ".odp",
    ".epub",
}

CODE_EXTS = {
    ".py",
    ".pyw",
    ".js",
    ".ts",
    ".jsx",
    ".tsx",
    ".html",
    ".css",
    ".cpp",
    ".c",
    ".h",
    ".cs",
    ".java",
    ".rb",
    ".php",
    ".go",
    ".rs",
    ".sql",
    ".sh",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".xml",
    ".md",
}

MEDIA_EXTS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".svg",
    ".bmp",
    ".ico",
    ".heic",
    ".psd",
    ".mp4",
    ".mkv",
    ".avi",
    ".mov",
    ".webm",
    ".wmv",
    ".mp3",
    ".wav",
    ".flac",
    ".ogg",
    ".m4a",
}


def is_hidden(path: Path) -> bool:
    attrs = ctypes.windll.kernel32.GetFileAttributesW(str(path))
    if attrs == -1:
        return path.name.startswith(".")
    return bool(attrs & 0x2) or path.name.startswith(".")

def format_size(size_bytes: int) -> str:
    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024:
            return f"{size_bytes} B" if unit == "B" else f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} TB"

parser = argparse.ArgumentParser(prog="wls", description="Windows-native ls command")
parser.add_argument("path", nargs="?", default=".", help="Folder to list")
parser.add_argument("-a", "--all", action="store_true", help="Show hidden files")
parser.add_argument("-l", "--long", action="store_true", help="Show file sizes and dates")
args = parser.parse_args()

target = Path(args.path).resolve()
if not target.exists():
    print(f"wls: cannot access '{args.path}': No such file or directory")
    sys.exit(1)

items = sorted(target.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))

for item in items:
    
    if not args.all and is_hidden(item):
        continue

    
    if item.is_dir():
        colored_name = f"{BLUE}{item.name}/{RESET}"
    else:
        ext = item.suffix.lower()
        if ext in EXEC_EXTS:
            color = GREEN
        elif ext in ARCHIVE_EXTS:
            color = YELLOW
        elif ext in CODE_EXTS:
            color = CYAN
        elif ext in MEDIA_EXTS:
            color = MAGENTA
        elif ext in DOC_EXTS:
            color = WHITE
        else:
            color = RESET
        colored_name = f"{color}{item.name}{RESET}"

    
    if not args.long:
        print(colored_name)
    else:
        info = item.stat()
        size = "<DIR>" if item.is_dir() else format_size(info.st_size)
        date = datetime.fromtimestamp(info.st_mtime).strftime("%Y-%m-%d %H:%M")
        print(f"{size:>10}  {date}  {colored_name}")
