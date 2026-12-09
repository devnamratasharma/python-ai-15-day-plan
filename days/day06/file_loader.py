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
    import argparse
    
    parser = argparse.ArgumentParser(description="Load a .txt, .json or .csv file")
    parser.add_argument("--path", nargs="+",  required=True, help="File to load")
    args = parser.parse_args()

    for arg in args.path:
        try:
            data = load_file(arg)
            print(f"Loaded {arg}: {type(data).__name__}")
            print(data)
        except (FileNotFoundError, ValueError) as e:
            print(f"Skipped {arg}: {e}")
