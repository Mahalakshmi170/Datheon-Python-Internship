import os
import shutil
from pathlib import Path
from datetime import datetime

CATEGORIES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Code": [".py", ".java", ".cpp", ".c", ".html", ".css", ".js"],
    "Audio": [".mp3", ".wav", ".aac"],
}

def get_category(extension):
    for category, extensions in CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return "Others"


def organize_files(folder_path):

    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("\nError: Invalid folder path!")
        return

    moved = 0
    skipped = 0
    errors = 0

    print("\n" + "=" * 55)
    print("          SMART FILE ORGANIZER")
    print("=" * 55)

    for item in list(folder.iterdir()):

        if item.is_file():

            category = get_category(item.suffix)
            destination_folder = folder / category

            try:
                destination_folder.mkdir(exist_ok=True)

                destination = destination_folder / item.name

                if destination.exists():
                    name = item.stem
                    extension = item.suffix
                    counter = 1

                    while destination.exists():
                        new_name = f"{name}_{counter}{extension}"
                        destination = destination_folder / new_name
                        counter += 1

                shutil.move(str(item), str(destination))

                print(f"[MOVED] {item.name} --> {category}/")
                moved += 1

            except PermissionError:
                print(f"[SKIPPED] Permission denied: {item.name}")
                skipped += 1

            except OSError as error:
                print(f"[ERROR] {item.name}: {error}")
                errors += 1

    print("\n" + "=" * 55)
    print("             ORGANIZATION REPORT")
    print("=" * 55)

    print(f"Files successfully moved : {moved}")
    print(f"Files skipped            : {skipped}")
    print(f"Errors                   : {errors}")
    print(f"Completed at             : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")

    print("=" * 55)
    print("File organization completed successfully!")


def main():

    print("\n========================================")
    print("       SMART FILE ORGANIZER")
    print("========================================")

    folder_path = input("\nEnter folder path to organize: ").strip().strip('"')

    organize_files(folder_path)


if __name__ == "__main__":
    main()