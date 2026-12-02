"""
file_mover_logic.py  --  BACKEND of the JPG File Mover
CodeAlpha Python Programming Internship | Task 3: Task Automation with Python Scripts

Automation chosen: "Move all .jpg files from a folder to a new folder."

This file holds all the work (finding files, creating the folder, moving).
It has NO input() calls, so it is easy to test. The console program
(file_mover.py) imports and uses these functions.

Concepts used: os, shutil, functions, file handling.
"""

import os
import shutil

# File endings that count as JPG images (checked in lowercase)
JPG_EXTENSIONS = (".jpg", ".jpeg")


def find_jpg_files(folder):
    """Return the names of all .jpg / .jpeg files directly inside `folder`.
    Works for capital letters too (PHOTO.JPG). Sub-folders are ignored.
    """
    jpg_files = []
    for name in os.listdir(folder):
        full_path = os.path.join(folder, name)
        if os.path.isfile(full_path) and name.lower().endswith(JPG_EXTENSIONS):
            jpg_files.append(name)
    return sorted(jpg_files)


def make_unique_path(destination, filename):
    """If a file with the same name already exists in the destination,
    add _1, _2, ... so nothing is overwritten.   photo.jpg -> photo_1.jpg
    """
    path = os.path.join(destination, filename)
    base, extension = os.path.splitext(filename)
    counter = 1
    while os.path.exists(path):
        path = os.path.join(destination, f"{base}_{counter}{extension}")
        counter += 1
    return path


def move_jpg_files(source, destination):
    """Move every .jpg file from `source` to `destination`.

    - Creates the destination folder if it does not exist.
    - Never overwrites an existing file (renames the new one instead).
    - Returns a list of (old_name, new_name) pairs for the files moved.

    Raises:
        FileNotFoundError  if the source folder does not exist
        ValueError         if source and destination are the same folder
    """
    if not os.path.isdir(source):
        raise FileNotFoundError(f"Source folder not found: {source}")
    if os.path.abspath(source) == os.path.abspath(destination):
        raise ValueError("Source and destination must be different folders.")

    jpg_files = find_jpg_files(source)

    os.makedirs(destination, exist_ok=True)

    moved = []
    for name in jpg_files:
        old_path = os.path.join(source, name)
        new_path = make_unique_path(destination, name)
        shutil.move(old_path, new_path)
        moved.append((name, os.path.basename(new_path)))
    return moved
