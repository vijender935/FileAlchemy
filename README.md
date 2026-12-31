# FileAlchemy

A Python file-management and image-processing tool built for learning Python, Git, and software development.

The app is a command-line menu. It reads files from a working folder on device storage, runs one menu action, then exits.

---

## Version

**Current Version:** 3.1.0

The version shown at startup comes from `VERSION` in `src/config.py`. That file is the single source of truth for the project name and version.

---

## Features

### File information
When the app starts, it lists every file in the input folder and prints:
- File size
- Image resolution
- Image format
- Image orientation
- Image mode
- Color depth
- DPI

Non-image files still appear in the list. Image fields show `Unknown` when Pillow cannot read the file.

### File operations
- Rename file
- Copy file
- Move file
- Delete file

Copy and move write into the output folder. If the destination name already exists, the app adds a suffix such as `photo (1).jpg`.

### Batch operations
- Batch rename
- Batch copy
- Batch move
- Batch delete

Batch rename sorts files by name and applies a prefix: `prefix_001.ext`, `prefix_002.ext`, and so on.

### Search and filter
- Search files by name
- Filter by extension
- Sort files by name, size, or date
- File statistics (total files, total size, image count)

Image statistics count `.jpg`, `.jpeg`, `.png`, and `.webp` files.

### Image processing
- Resize image
- Batch resize images
- Convert image format
- Batch image format conversion

Resize always uses the defaults in `src/config.py`: **1080 × 2340**, with Lanczos resampling. Convert and batch convert accept `jpg`, `png`, or `webp`. JPEG conversion first converts the image to RGB.

### AI Image Enhancement
Menu option **17** enhances one image and saves it under the output folder.

Current behaviour, from `src/ai_processor.py`:
- Opens the selected file with Pillow
- Applies `ImageFilter.DETAIL`
- Applies `ImageFilter.SHARPEN`
- Saves the result to `output/AI_Enhanced/` using the original file name

Enhancement uses Pillow filters only, with the same Pillow install as resize and convert.

Requirements:
- Pillow installed
- A readable image in the input folder
- Write access to the working storage folders listed below

If enhancement fails, the app prints the error string and does not write a success log line.

### Safety and logging
- Input validation for file numbers, empty names, and menu choices
- Duplicate filename protection on copy and move
- Action logging to `logs/app.log`

Delete and batch delete ask for confirmation first.

---

## Menu

```
1. Rename File
2. Copy File
3. Move File
4. Delete File
5. Batch Rename
6. Batch Copy
7. Batch Move
8. Batch Delete
9. Search File
10. Filter Files
11. Sort Files
12. File Statistics
13. Resize Image
14. Batch Resize Images
15. Convert Image Format
16. Batch Convert Images
17. AI Image Enhancement
0. Exit
```

The program handles one choice, then ends. Start it again for another action.

---

## Project structure

Repository files on `main`:

```
FileAlchemy/
├── .github/
│   └── workflows/
│       └── python-check.yml
├── src/
│   ├── main.py
│   ├── file_manager.py
│   ├── logger.py
│   ├── config.py
│   ├── ai_processor.py
│   └── utils.py
├── .gitignore
└── README.md
```

`src/utils.py` is present and currently empty. `src/ai_processor.py` implements menu option 17.

Working folders live on device storage, outside the Git repository. `src/config.py` sets the working root to the Termux/Android path:

```
/storage/emulated/0/SuperFileManager
```

On startup the app creates these folders under that root if they are missing:

```
/storage/emulated/0/SuperFileManager/
├── input/
├── output/
│   └── AI_Enhanced/
├── backup/
├── logs/
├── docs/
└── tests/
```

Put the files you want to manage in `input/`. Copy, move, resize, and convert write to `output/`. Enhancement writes to `output/AI_Enhanced/`. Logs go to `logs/app.log`.

The `backup/`, `docs/`, and `tests/` folders are created at runtime. The current menu leaves them unused.

The working-root folder name is still `SuperFileManager` because that path is what the running app uses today.

---

## Requirements

- Python 3
- Pillow (PIL)

CI installs Python 3.11 and `pillow==9.5.0`, then runs `pylint src/ --errors-only`.

Resize uses `Image.Resampling.LANCZOS`, which needs a Pillow release that provides `Image.Resampling`.

The standard library modules used by the app are `pathlib`, `shutil`, and `datetime`.

The working path is the Android shared-storage location above, which matches a Termux setup.

---

## How to run

Clone the repository:

```bash
git clone https://github.com/vijender935/FileAlchemy.git
```

Go to the project:

```bash
cd FileAlchemy
```

Install the dependency:

```bash
pip install pillow
```

To match CI exactly:

```bash
pip install "pillow==9.5.0"
```

Add at least one file to the working input folder:

```bash
/storage/emulated/0/SuperFileManager/input
```

Run from the repository root:

```bash
python src/main.py
```

The app prints `FileAlchemy` and version `3.1.0`, creates the working folders, lists files in `input/`, then shows the menu.

Startup creates `input/` if it is missing. If that folder has no files, the app prints `No files found.` and exits.

---

## Future plans

- AI Wallpaper Generator
- AI Background Removal
- AI Upscaling
- Face Detection
- Google Drive Sync
- Cloud Backup
- Multi-thread Processing
- GUI Version

---

## Author

**Vijender**

GitHub:
https://github.com/vijender935

---

## Support

If you like this project, please star this repository.
