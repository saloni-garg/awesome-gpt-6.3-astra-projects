#!/usr/bin/env python3
"""Check that links in README.md still resolve.

Usage:
    python3 scripts/check_links.py [--list]

Without flags, sends a HEAD request (falling back to GET) for every
external link and prints one line per link. Exit code is 1 if any link
returns 404/410 or fails to connect. 401/403/429 are reported as
"blocked" rather than broken: X and Reddit often refuse automated
checks for pages that load fine in a browser.
"""

import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)")
BLOCKED = {401, 403, 429}
BROKEN = {404, 410}


def extract_links(text):
    seen = []
    for url in LINK_RE.findall(text):
        if url not in seen:
            seen.append(url)
    return seen


def check(url, timeout=15):
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(
            url, method=method, headers={"User-Agent": "awesome-list-link-check"}
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.status
        except urllib.error.HTTPError as error:
            if method == "HEAD" and error.code in (403, 405):
                continue
            return error.code
        except Exception:
            if method == "HEAD":
                continue
            return None
    return None


def main():
    links = extract_links(README.read_text(encoding="utf-8"))
    if "--list" in sys.argv:
        for url in links:
            print(url)
        print(f"{len(links)} links", file=sys.stderr)
        return 0

    broken = 0
    for url in links:
        status = check(url)
        if status is None or status in BROKEN:
            label = "BROKEN"
            broken += 1
        elif status in BLOCKED:
            label = "blocked (check in a browser)"
        else:
            label = "ok"
        print(f"{status or '---'} {label:32} {url}")
    print(f"\n{len(links)} links, {broken} broken", file=sys.stderr)
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
