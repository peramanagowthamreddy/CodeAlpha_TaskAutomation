# CodeAlpha_TaskAutomation

A Python automation script for the CodeAlpha Python Programming Internship
(Task 3: Task Automation with Python Scripts).

**Automation chosen:** move all `.jpg` files from a folder into a new folder.

## What it does
1. Asks for a source folder and a new folder name.
2. Lists all `.jpg` / `.jpeg` files found (capital letters like `.JPG` also work).
3. Asks for confirmation, then creates the new folder and moves the files.
4. If a file with the same name already exists, it is renamed (`photo_1.jpg`) so nothing is overwritten.
5. Shows clear error messages if the folder doesn't exist.

## Project structure
| File | Purpose |
|------|---------|
| `file_mover_logic.py` | Backend: finds the files, creates the folder, moves them (`os`, `shutil`) |
| `file_mover.py` | Console program: input/output and confirmation |
| `create_sample_files.py` | Makes a practice folder with dummy files for testing/demo |
| `test_file_mover.py` | Tests for the backend |

## How to run
1. Install Python 3.8 or newer.
2. (Optional) Create practice files: `python create_sample_files.py`
3. Run: `python file_mover.py`
4. Enter the source folder (e.g. `sample_folder`) and the new folder name (or press Enter for `jpg_images`).
5. Type `yes` to confirm.
6. (Optional) Run the tests: `python test_file_mover.py`

## Sample run
```
Enter the source folder path: sample_folder
Enter the NEW folder name/path for the images [default: jpg_images]:

Found 3 .jpg file(s):
  - holiday.JPG
  - photo1.jpg
  - photo2.jpg

Move them to 'jpg_images'? (yes/no): yes

Done! Moved 3 file(s) to 'jpg_images':
  holiday.JPG
  photo1.jpg
  photo2.jpg
```

## Concepts used
`os`, `shutil`, functions, loops, file handling, error handling.
