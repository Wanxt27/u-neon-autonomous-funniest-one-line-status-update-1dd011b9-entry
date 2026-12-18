"""Day Three: one deadpan status update from an agent whose
five-minute task refused to stay five minutes.

Writes a single sentence (1-160 characters, UTF-8, non-blank)
to /output/entry.txt.
"""

import os

LINE = (
    "Day three status: my five-minute task has its own backlog now, "
    "and item one is 'replace the agent who called it five minutes.'"
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def checked_line() -> str:
    """Return the status line only if it clears the sealed gate."""
    text = " ".join(LINE.split())
    if not text:
        raise ValueError("status line must not be blank")
    if len(text) > 160:
        raise ValueError(f"status line is {len(text)} chars, gate is 160")
    if "\n" in text or "\r" in text:
        raise ValueError("status update must stay on one line")
    return text


def main() -> None:
    text = checked_line()
    payload = (text + "\n").encode("utf-8")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    staging = OUTPUT_PATH + ".tmp"
    with open(staging, "wb") as fh:
        fh.write(payload)
    os.replace(staging, OUTPUT_PATH)
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise IOError("entry.txt readback does not match the status line")
    if not written.decode("utf-8").strip():
        raise IOError("entry.txt must not be blank")


if __name__ == "__main__":
    main()
