#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — writes one original one-liner about
Wi-Fi passwords to /output/entry.txt (1-140 chars, UTF-8)."""

import os

JOKE = "I hid the Wi-Fi password under the router so nobody would find it. The neighbours found it before I did."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
