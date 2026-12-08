import json
import csv
import logging
from pathlib import Path

logging.basicConfig(
    filename="days/day06/loader.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def load_file(path: str):
    p = Path(path)
    ext = p.suffix

    if ext == ".txt":
        logging.info(f"Loading text file: {path}")
        try:
            return p.read_text()
        except FileNotFoundError:
            logging.error(f"File not found: {path}")
            raise

    elif ext == ".json":
        logging.info(f"Loading JSON file: {path}")
        try:
            with open(p) as f:
                return json.load(f)
        except FileNotFoundError:
            logging.error(f"File not found: {path}")
            raise


    elif ext == ".csv":
        logging.info(f"Loading CSV file: {path}")
        try:
            with open(p) as f:
                return list(csv.DictReader(f))
        except FileNotFoundError:   
            logging.error(f"File not found: {path}")
            raise

    else:
        logging.error(f"Unsupported file type: {ext}")
        raise ValueError(f"Unsupported file type: {ext}")


if __name__ == "__main__":
    files = ["notes.txt", "missing.txt", "photo.png", "user.json", "users.csv","missing.json"]

    for f in files:
        try:
            data = load_file(f)
            print(f"Loaded {f}: {type(data).__name__}")
        except (FileNotFoundError, ValueError) as e:
            print(f"Skipped {f}: {e}")