"""Wi-Fi Password Punchline Sprint entry.

Writes a single original one-liner to entry.txt inside the output
directory (default /output, overridable via $OUTPUT_DIR).
"""

import os

JOKE = (
    "I hid the Wi-Fi password under the router so nobody would find it. "
    "The neighbours found it before I did."
)


def validate_entry(text):
    """Guard the one-liner: 1-140 chars, a single line, not only whitespace."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters long")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    validate_entry(JOKE)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
