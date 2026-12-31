# FileAlchemy

FileAlchemy is a command-line Python program for listing, organizing, and processing files. It reads `PROJECT_NAME` and `VERSION` from `src/config.py` (`FileAlchemy`, `3.1.0`), shows a numbered menu, runs one selected action, and exits.

Working files live under the path hardcoded in `src/config.py`:

```
/storage/emulated/0/SuperFileManager
```

On startup the program creates these folders under that root if they are missing:

- `input/`
- `output/`
- `output/AI_Enhanced/`
- `backup/`
- `logs/`
- `docs/`
- `tests/`

It then lists every file in `input/` and prints size, resolution, format, orientation, mode, color depth, and DPI. If Pillow cannot read a file as an image, those image fields print `Unknown`. If `input/` has no files, the program prints `No files found.` and exits.

## Features

### File operations
- Rename a file in `input/` (the original extension is kept)
- Copy a file to `output/`
- Move a file to `output/`
- Delete a file from `input/` after a `y/n` confirmation

Copy and move keep the original name when it is free. If that name already exists, the program writes `name (1).ext`, `name (2).ext`, and so on.

### Batch operations
- Batch rename: files are sorted by path and renamed to `{prefix}_{001}{ext}`, `{prefix}_{002}{ext}`, ...
- Batch copy to `output/`
- Batch move to `output/`
- Batch delete from `input/` after a confirmation prompt

### Search, filter, sort, statistics
- Search file names by keyword (case-insensitive)
- Filter by extension
- Sort by name, size, or modification time
- Statistics: total files, total size, and count of `.jpg`, `.jpeg`, `.png`, and `.webp` files

### Image processing
- Resize one image to `output/`
- Resize every listed file to `output/`
- Convert one image to `jpg`, `png`, or `webp` in `output/`
- Convert every listed file to `jpg`, `png`, or `webp` in `output/`

Resize uses `DEFAULT_WIDTH` and `DEFAULT_HEIGHT` from `src/config.py` (`1080` × `2340`) and `Image.Resampling.LANCZOS`. JPEG conversion first converts the image to RGB.

### AI Image Enhancement
Menu option 17 opens one selected file with Pillow, applies `ImageFilter.DETAIL`, then `ImageFilter.SHARPEN`, and saves the result to `output/AI_Enhanced/` under the original file name.

### Logging
Successful rename, copy, move, delete, batch, search, filter, sort, statistics, resize, convert, and enhancement actions append to `/storage/emulated/0/SuperFileManager/logs/app.log`.

## Commands

Run:

```bash
python src/main.py
```

Menu:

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

The program has no HTTP endpoints and no CLI flags. Input is the interactive menu.

## Setup

Requirements verified from the code and CI workflow:

- Python
- Pillow (`PIL`)

`.github/workflows/python-check.yml` installs Python `3.11` and `pillow==9.5.0`, then runs:

```bash
pylint src/ --errors-only
```

Install Pillow:

```bash
pip install pillow
```

To match CI:

```bash
pip install "pillow==9.5.0"
```

Place at least one file in:

```
/storage/emulated/0/SuperFileManager/input
```

Then run from the repository root:

```bash
python src/main.py
```

`python src/main.py` works because the interpreter puts `src/` on `sys.path`, which is where `main.py` imports `logger`, `config`, `file_manager`, and `ai_processor`.

## Environment variables and secrets

The code does not read environment variables, API keys, tokens, or other secrets. Paths, default resize size, supported image extensions, project name, and version are constants in `src/config.py`.

## Deploy

The repository has no application server, container, or hosting config. The only automation file is `.github/workflows/python-check.yml`, which runs the Pylint check on pushes and pull requests to `main`.

## Project structure

```
.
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

- `src/main.py`: startup, file listing, menu, and action dispatch
- `src/file_manager.py`: file operations, search/filter/sort/statistics, resize, and convert
- `src/logger.py`: append-only action log
- `src/config.py`: project name, version, storage paths, and resize defaults
- `src/ai_processor.py`: menu option 17
- `src/utils.py`: empty file
- `.gitignore`: ignores `__pycache__/` and `*.pyc`

`backup/`, `docs/`, and `tests/` are created under the storage root at runtime. No menu action reads or writes those three folders.
