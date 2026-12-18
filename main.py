"""Houseplant's one-line complaint: writes the entry line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Seven days dry. I dropped exactly one leaf in each of your shoes. "
    "Water me tonight or find out where the rest are going."
)


def output_dir() -> Path:
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env)
    server = Path("/output")
    if server.is_dir() and os.access(server, os.W_OK):
        return server
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    # One tight message: collapse any stray whitespace, then enforce the
    # gate (UTF-8 text, 1-160 characters, not only white space) locally so
    # a bad edit fails here instead of scoring Valid 0 on the server.
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 160, f"entry line is {len(line)} characters"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # Write atomically via a sibling temp file, then rename into place, so
    # the scorer can never observe a half-written entry.txt.
    tmp = target / "entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(line)
    os.chmod(tmp, 0o644)
    os.replace(tmp, target / "entry.txt")


if __name__ == "__main__":
    main()
