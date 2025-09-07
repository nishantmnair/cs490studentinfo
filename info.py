#!/usr/bin/env python3
# Minimal POST-only script per assignment requirements.

import json
import re
import sys
import urllib.request
import urllib.error

URL = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

OPERATION = "POST"

payload = {
    "UCID": "nmn3",
    "first_name": "Nishant",
    "last_name": "Nair",
    "github_username": "nishantmnair",
    "discord_username": "_rain09",
    "favorite_cartoon": "Phineas and Ferb",
    "favorite_language": "Python",
    "movie_or_game_or_book": "Fifa",
    "section": "101"
}

UCID_PATTERN = re.compile(r"^[A-Za-z]{2,4}\d+$")

def fail(msg: str) -> None:
    print(msg)
    sys.exit(1)

def validate_payload(d: dict) -> None:
    if not UCID_PATTERN.fullmatch(d["UCID"].strip()):
        print("Error: UCID must be 2–4 letters followed by at least one digit")
        sys.exit(1)
    for k, v in d.items():
        if isinstance(v, str):
            d[k] = v.strip()

def main():
    if OPERATION in ("POST", "PUT"):
        validate_payload(payload)
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            BASE_URL,
            data=data,
            headers={"Content-Type": "application/json"},
            method=OPERATION,
        )
    elif OPERATION in ("GET", "DELETE"):
        url = f"{BASE_URL}?UCID={payload['UCID']}&section={payload['section']}"
        req = urllib.request.Request(url, method=OPERATION)
    else:
        fail(f"Unknown operation: {OPERATION}")

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            print("Status:", resp.status)
            print("Body:", resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        print(f"HTTP error {e.code}: {body}")
    except urllib.error.URLError as e:
        print(f"Network error: {e.reason}")

if __name__ == "__main__":
    main()