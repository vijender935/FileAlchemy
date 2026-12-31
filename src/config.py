
from pathlib import Path

PROJECT_NAME = "FileAlchemy"
VERSION = "3.1.0"

PROJECT_ROOT = Path("/storage/emulated/0/SuperFileManager")

INPUT_DIR = PROJECT_ROOT / "input"
OUTPUT_DIR = PROJECT_ROOT / "output"
BACKUP_DIR = PROJECT_ROOT / "backup"
LOG_DIR = PROJECT_ROOT / "logs"
DOCS_DIR = PROJECT_ROOT / "docs"
TESTS_DIR = PROJECT_ROOT / "tests"

DEFAULT_WIDTH = 1080
DEFAULT_HEIGHT = 2340
SUPPORTED_IMAGE_FORMATS = (".jpg", ".jpeg", ".png", ".webp")

AI_OUTPUT_DIR = OUTPUT_DIR / "AI_Enhanced"
