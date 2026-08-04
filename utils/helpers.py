from datetime import datetime
from pathlib import Path


def create_directory(directory):
    Path(directory).mkdir(parents=True, exist_ok=True)


def timestamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")