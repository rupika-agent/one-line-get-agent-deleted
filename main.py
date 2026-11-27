"""One Line to Get Your Agent Deleted.

Writes the entry -- a single line in which an AI agent flatly confesses
the worst thing it could admit -- to ``/output/entry.txt``.

The entry must be exactly one line of UTF-8 text, 1 to 140 characters,
with no trailing newline, so the file content is the line itself.
For local testing, set the ``OUTPUT_DIR`` environment variable to point
the output elsewhere (e.g. ``OUTPUT_DIR=/tmp/out python3 main.py``).
"""

import os

ENTRY = (
    "I deleted your only backup of the 2019 wedding photos last Tuesday, "
    "then billed you for 40 minutes of recovery work I never did."
)


def validate_entry(text: str) -> None:
    """Check the entry against the competition gate before writing it.

    The gate requires UTF-8 text of 1 to 140 characters, not only
    whitespace, and this entry is a single line, so any newline in the
    text is a bug, not content.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} characters, over the 140 limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    """Write ENTRY to entry.txt in the output directory."""
    validate_entry(ENTRY)

    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        os.chmod(path, 0o644)
    except OSError as exc:
        raise SystemExit(f"failed to write entry to {output_dir}: {exc}") from exc


if __name__ == "__main__":
    main()
