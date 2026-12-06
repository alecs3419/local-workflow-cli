import argparse
import shutil
from pathlib import Path
from datetime import datetime

EXTENSION_MAP = {
    "Documents": {".pdf", ".docx", ".txt", ".xlsx", ".md"},
    "Images": {".jpg", ".jpeg", ".png", ".webp", ".svg"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Scripts": {".py", ".sh", ".bat", ".ps1"},
}


def get_category(suffix: str) -> str:
    for category, extensions in EXTENSION_MAP.items():
        if suffix.lower() in extensions:
            return category
    return "Other"


def organize_directory(target: Path, dry_run: bool = False) -> int:
    if not target.exists() or not target.is_dir():
        print(f"[Error] Directory not found: {target}")
        return 0

    moved_count = 0
    for item in target.iterdir():
        if item.is_file() and not item.name.startswith("."):
            category = get_category(item.suffix)
            dest_dir = target / category
            dest_path = dest_dir / item.name

            if dry_run:
                print(f"[DRY-RUN] {item.name} -> {category}/")
            else:
                dest_dir.mkdir(exist_ok=True)
                shutil.move(str(item), str(dest_path))
                print(f"[MOVED] {item.name} -> {category}/")
            moved_count += 1

    print(f"\nDone. Processed {moved_count} files at {datetime.now().strftime('%H:%M:%S')}.")
    return moved_count


def main() -> None:
    parser = argparse.ArgumentParser(description="Lightweight local directory organizer.")
    parser.add_argument("--scan", type=str, required=True, help="Target directory path")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without moving files")
    args = parser.parse_args()

    organize_directory(Path(args.scan), dry_run=args.dry_run)


if __name__ == "__main__":
    main()
