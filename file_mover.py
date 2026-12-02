"""
file_mover.py  --  CONSOLE PROGRAM (front end) of the JPG File Mover
CodeAlpha Python Programming Internship | Task 3: Task Automation with Python Scripts

Run:   python file_mover.py
It asks for a source folder and a new folder, shows the .jpg files it
found, and moves them after you confirm.
"""

from file_mover_logic import find_jpg_files, move_jpg_files


def main():
    print("=" * 52)
    print("      JPG FILE MOVER  (Task Automation)")
    print("=" * 52)

    source = input("Enter the source folder path: ").strip().strip('"')
    destination = input("Enter the NEW folder name/path for the images "
                        "[default: jpg_images]: ").strip().strip('"')
    if destination == "":
        destination = "jpg_images"

    # Step 1: look for .jpg files
    try:
        jpg_files = find_jpg_files(source)
    except FileNotFoundError:
        print(f"\nError: the folder '{source}' was not found.")
        return
    except PermissionError:
        print(f"\nError: no permission to read '{source}'.")
        return

    if not jpg_files:
        print("\nNo .jpg files found in that folder. Nothing to move.")
        return

    print(f"\nFound {len(jpg_files)} .jpg file(s):")
    for name in jpg_files:
        print("  -", name)

    # Step 2: confirm, then move
    answer = input(f"\nMove them to '{destination}'? (yes/no): ").strip().lower()
    if answer not in ("yes", "y"):
        print("Cancelled. No files were moved.")
        return

    try:
        moved = move_jpg_files(source, destination)
    except (ValueError, OSError) as error:
        print("\nError:", error)
        return

    print(f"\nDone! Moved {len(moved)} file(s) to '{destination}':")
    for old_name, new_name in moved:
        if old_name == new_name:
            print(f"  {old_name}")
        else:
            print(f"  {old_name}  ->  {new_name}  (renamed, name already existed)")


if __name__ == "__main__":
    main()
