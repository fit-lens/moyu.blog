# -*- coding: utf-8 -*-
"""GitHub OAuth device-flow helper (github.com/login/device).

Usage:
  python tools/github_auth.py start      # request a user code
  python tools/github_auth.py poll       # poll until authorized, save token
"""
import json
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import certifi

CLIENT_ID = "178c6fc778ccc68e1d6a"  # public GitHub CLI OAuth app id (device flow)
SCOPE = "repo"
STATE = Path(__file__).resolve().parent.parent / ".github-auth.json"
CTX = ssl.create_default_context(cafile=certifi.where())
UA = {"Accept": "application/json", "User-Agent": "moyu-blog-publisher"}


def post(url, data):
    body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(url, data=body, headers={**UA, "Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=30, context=CTX) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as err:
        return json.loads(err.read().decode() or "{}")


def start():
    payload = post(
        "https://github.com/login/device/code",
        {"client_id": CLIENT_ID, "scope": SCOPE},
    )
    if "device_code" not in payload:
        print(json.dumps(payload, indent=2))
        sys.exit(1)
    STATE.write_text(json.dumps(payload), encoding="utf-8")
    print("USER_CODE=" + payload["user_code"])
    print("VERIFY_URL=" + payload["verification_uri"])
    print("EXPIRES_IN=" + str(payload["expires_in"]))
    print("INTERVAL=" + str(payload["interval"]))


def poll():
    payload = json.loads(STATE.read_text(encoding="utf-8"))
    interval = max(5, int(payload.get("interval", 5)))
    deadline = time.time() + int(payload.get("expires_in", 900))
    while time.time() < deadline:
        result = post(
            "https://github.com/login/oauth/access_token",
            {
                "client_id": CLIENT_ID,
                "device_code": payload["device_code"],
                "grant_type": "urn:ietf:params:oauth:grant-type:device_code",
            },
        )
        if "access_token" in result:
            STATE.write_text(json.dumps(result), encoding="utf-8")
            print("AUTHORIZED scope=" + str(result.get("scope")))
            return
        error = result.get("error")
        if error == "authorization_pending":
            time.sleep(interval)
            continue
        if error == "slow_down":
            interval += 5
            time.sleep(interval)
            continue
        print("FAILED " + json.dumps(result, ensure_ascii=False))
        sys.exit(1)
    print("EXPIRED")
    sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("start", "poll"):
        print(__doc__)
        sys.exit(2)
    start() if sys.argv[1] == "start" else poll()
