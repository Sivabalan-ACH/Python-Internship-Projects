from pathlib import Path
import shutil

def main():
    folder = Path(input("Test folder path: ")).expanduser()
    if not folder.is_dir():
        print("Folder not found.")
        return
    groups = {
        "Documents": {".pdf", ".txt", ".docx"},
        "Images": {".jpg", ".jpeg", ".png"},
        "Videos": {".mp4", ".avi"},
        "Archives": {".zip", ".rar"}
    }
    for file in folder.iterdir():
        if not file.is_file():
            continue
        for group, extensions in groups.items():
            if file.suffix.lower() in extensions:
                target = folder / group / file.name
                if target.exists():
                    print("Skipped duplicate:", file.name)
                else:
                    target.parent.mkdir(exist_ok=True)
                    shutil.move(str(file), str(target))
                    print("Moved:", file.name)
                break

if __name__ == "__main__":
    main()
