#!/usr/bin/env python3
"""Fetch current IDFM disruptions and save the JSON response."""

from datetime import datetime
import json
import os
import time
from pathlib import Path

import requests
from dotenv import load_dotenv


API_URL = (
    "https://prim.iledefrance-mobilites.fr/"
    "marketplace/disruptions_bulk/disruptions/v2"
)
SCRIPT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = SCRIPT_DIR / "results"


def main() -> None:
    load_dotenv(SCRIPT_DIR / ".env")
    api_key = os.getenv("APIKEY")
    if not api_key:
        raise RuntimeError(
            f"APIKEY is not set. Add it to {SCRIPT_DIR / '.env'} "
            "or export it in the environment."
        )

    response = requests.get(
        API_URL,
        headers={
            "apikey": api_key,
            "User-Agent":"Mozilla/5.0 (Windows NT 10.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/42.0.2311.135 Safari/537.36 Edge/12.10136"
        },
        timeout=30,
    )
    response.raise_for_status()
    payload = response.json()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    while True:
        filename = datetime.now().astimezone().strftime(
            "disrup%Y-%m-%d-%H-%M-%S.json"
        )
        output_file = RESULTS_DIR / filename
        try:
            output = output_file.open("x", encoding="utf-8")
            break
        except FileExistsError:
            time.sleep(0.01)
            continue

    with output:
        json.dump(payload, output, ensure_ascii=False, indent=2)
        output.write("\n")

    print(f"Disruptions saved to {output_file}")


if __name__ == "__main__":
    main()
