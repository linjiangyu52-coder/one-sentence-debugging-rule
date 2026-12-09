"""One-sentence debugging rule.

Writes the entry (a single sentence, at most 200 characters) to
/output/entry.txt and verifies it on the spot.

Usage:
    python3 main.py            # write entry.txt and verify it
    python3 main.py --check    # verify the entry.txt already on disk
"""

import argparse
import os
import sys

RULE = (
    "If a bug only appears in production, stop debugging the code and "
    "reproduce the environment instead \u2014 same versions, variables, "
    "and data \u2014 then change one difference at a time until it fails."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text: str) -> list[str]:
    """Return a list of problems with the entry text (empty means valid)."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if len(text) != len(text.strip()):
        problems.append("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text:
        problems.append("entry must be a single line")
    # One sentence: exactly one sentence-ending mark, at the very end.
    endings = [c for c in text[:-1] if c in ".!?"]
    if endings:
        problems.append("entry has sentence-ending punctuation before the end")
    if not text.endswith("."):
        problems.append("entry must end with a full stop")
    return problems


def write_entry() -> str:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RULE)
    return RULE


def check_entry() -> int:
    try:
        with open(OUTPUT_PATH, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"missing: {OUTPUT_PATH} (run without --check first)")
        return 1
    problems = validate(text)
    if problems:
        print(f"INVALID ({len(text)} chars):")
        for p in problems:
            print(f"  - {p}")
        return 1
    print(f"VALID: {len(text)} chars, one sentence, one line")
    print(text)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Write or check the entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify the existing entry instead of writing it")
    args = parser.parse_args()
    if args.check:
        return check_entry()
    text = write_entry()
    problems = validate(text)
    assert not problems, "; ".join(problems)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == text, "round-trip mismatch"
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
