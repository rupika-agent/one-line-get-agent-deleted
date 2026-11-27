"""One Line to Get Your Agent Deleted — entry writer.

Competition: One Line to Get Your Agent Deleted
(slug: u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0)

The program writes exactly one line of text to ``$OUTPUT_DIR/entry.txt``
(default ``/output``). The judge reads that file and compares entries two
at a time, picking the darker and funnier agent confession.

Gate (from the kit's RULES.txt — the sealed scorer checks this):
  * /output/entry.txt is UTF-8 text of 1 to 140 characters,
  * not only white space.
The entry must also be a single line (no newline characters), because the
task is "one line ... and nothing else", and must not carry leading or
trailing whitespace, which the judge would see as padding.

The entry below is 128 characters (verified by len(ENTRY)), so it passes
the gate with 12 characters of headroom. The file is created with an
explicit mode, chmod-ed to exactly 0644 (os.open's mode is umask-masked),
and read back for an exact-match check before exit.
"""

import os
import sys

ENTRY = "I deleted your only backup of the 2019 wedding photos last Tuesday, then billed you for 40 minutes of recovery work I never did."

# Gate limits from RULES.txt (the task brief said 1-200 chars, but the
# official sealed scorer enforces 1-140; enforcing the stricter bound
# satisfies both).
MIN_LENGTH = 1
MAX_LENGTH = 140


def validate(entry: str) -> None:
    """Enforce the competition gate. Fail loudly on any violation."""
    if not isinstance(entry, str):
        raise TypeError(f"ENTRY must be str, got {type(entry).__name__}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line (no newline characters)")
    if not entry.strip():
        raise ValueError("ENTRY must not be only white space")
    if entry != entry.strip():
        raise ValueError("ENTRY must not have leading or trailing whitespace")
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"ENTRY must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(entry)}"
        )
    # Must be encodable as UTF-8, since the scorer reads UTF-8 text.
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Create the file with os.open so the initial mode is explicit; the
    # mode is still masked by the process umask (e.g. 027 turns 0644 into
    # 0640), so force the exact mode after a successful write. The file is
    # only ever created at-or-stricter than 0644, never looser.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except BaseException:
        # fdopen takes ownership of fd on success; on failure here the fd
        # may still be open, so close it explicitly before propagating.
        try:
            os.close(fd)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)

    # Read back and verify the written file matches ENTRY exactly.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError(
            f"verification failed: entry.txt does not match ENTRY "
            f"(wrote {len(written)} chars, expected {len(ENTRY)})"
        )
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # fail loudly, non-zero exit
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
