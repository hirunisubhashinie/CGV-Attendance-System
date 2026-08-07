from pathlib import Path


# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# Data directories
DATA_DIR = BASE_DIR / "data"
IMAGE_DIR = DATA_DIR / "images"
SIGNATURE_DIR = DATA_DIR / "signatures"

# Output directories
OUTPUT_DIR = BASE_DIR / "output"
PROCESSED_DIR = OUTPUT_DIR / "processed"
GRAPH_DIR = OUTPUT_DIR / "graphs"
OUTPUT_SIGNATURE_DIR = OUTPUT_DIR / "signatures"

# Database
DATABASE_PATH = DATA_DIR / "attendance.db"

# XML
XML_PATH = DATA_DIR / "info.xml"


# Student IDs from the provided signing sheets
STUDENT_IDS = [
    "10000409",
    "10009301",
    "10009302",
    "10009303",
    "10009304",
    "10009306",
]


def create_directories():
    """
    Create required project directories if they do not exist.
    """

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    SIGNATURE_DIR.mkdir(parents=True, exist_ok=True)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    GRAPH_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_SIGNATURE_DIR.mkdir(parents=True, exist_ok=True)

    DATA_DIR.mkdir(parents=True, exist_ok=True)