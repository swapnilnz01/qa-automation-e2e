import csv
import os
from typing import List, Dict
from utils.logger import get_logger

logger = get_logger(__name__)

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def read_csv(filename: str) -> List[Dict]:
    """
    Reads a CSV file from the /data directory and returns a list of dicts.
    Each row becomes a dict with column headers as keys.

    Usage:
        users = read_csv("users.csv")
        for user in users:
            print(user["username"], user["password"])
    """
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Test data file not found: {filepath}")

    logger.info(f"Reading test data from: {filename}")
    rows = []
    with open(filepath, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            rows.append(dict(row))

    logger.debug(f"Loaded {len(rows)} rows from '{filename}'")
    return rows


def get_test_data(filename: str, filter_by: Dict = None) -> List[Dict]:
    """
    Read CSV and optionally filter rows by matching key-value pairs.

    Usage:
        admin_users = get_test_data("users.csv", filter_by={"role": "admin"})
    """
    rows = read_csv(filename)
    if filter_by:
        rows = [row for row in rows if all(row.get(k) == v for k, v in filter_by.items())]
        logger.debug(f"Filtered to {len(rows)} rows with: {filter_by}")
    return rows
