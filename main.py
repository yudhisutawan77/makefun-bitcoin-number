"""make.fun entry: Call the Bitcoin number.

Writes one short Bitcoin price call for 00:00 UTC on 8 December 2026
to the output path resolved below. Standard library only.
"""

import os
import sys

CALL_TEXT = (
    "Bitcoin: $42,800 at 00:00 UTC on 8 December 2026. "
    "With November's record $6.2B ETF outflows still bleeding and "
    "traders de-risking into the 8-9 December Fed meeting, price "
    "slips under $43,000 support toward $41,500."
)


def resolve_entry_path():
    """Resolve where entry.txt goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort only).
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def check_call(text):
    """Mirror the sealed gate: 1-280 chars of UTF-8, not blank only."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError("call must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("call must not be only whitespace")
    return encoded


def main():
    payload = check_call(CALL_TEXT)
    destination = resolve_entry_path()
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "wb") as sink:
        sink.write(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
