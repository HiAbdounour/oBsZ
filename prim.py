#!/usr/bin/env python3
"""Fetch current IDFM disruptions and save the JSON response."""

import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv


API_URL = (
    "https://prim.iledefrance-mobilites.fr/"
    "marketplace/disruptions_bulk/disruptions/v2"
)
SCRIPT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = SCRIPT_DIR / "results"
OUTPUT_FILE = RESULTS_DIR / "current_disruptions.json"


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
        headers={"apikey": api_key},
        timeout=30,
    )
    response.raise_for_status()
    payload = response.json()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True) # remove it later
    with OUTPUT_FILE.open("w", encoding="utf-8") as output:
        json.dump(payload, output, ensure_ascii=False, indent=2)
        output.write("\n")

    print(f"Disruptions saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
