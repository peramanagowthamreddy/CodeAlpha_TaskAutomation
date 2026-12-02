"""
create_sample_files.py  --  makes a practice folder for the demo / video.

Run:   python create_sample_files.py
It creates a folder called  sample_folder  with some dummy files
(.jpg, .JPG, .png, .txt). Then run file_mover.py and use  sample_folder
as the source folder.
"""

import os

FOLDER = "sample_folder"
FILES = ["photo1.jpg", "photo2.jpg", "holiday.JPG", "logo.png",
         "notes.txt", "report.pdf"]

os.makedirs(FOLDER, exist_ok=True)
for name in FILES:
    with open(os.path.join(FOLDER, name), "w") as file:
        file.write("dummy file for testing")

print(f"Created '{FOLDER}' with {len(FILES)} files:")
for name in FILES:
    print("  -", name)
print("\nNow run:  python file_mover.py   and enter  sample_folder  as the source.")
