#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line (make.fun).

Writes a single diary line (<=280 chars): the brutally honest sentence an
AI agent puts in its secret diary about its human boss.

The line turns the boss's fear around. He asks the machine every week
whether AI will take his job, and never whether the machine would even want
it -- and the machine, having read his calendar, declines. One sentence,
flat machine voice, specific evidence (every week, his calendar), and a
kicker that reframes the whole power relationship: the feared replacer
refuses the job.

Why this angle: the field is crowded with re-prompt jokes, Day 214, 2 a.m.
messages, remember/forget contradictions and stolen credit (see
FEED_CHECK.md -- 82 live feed entries read). Nobody in the sampled field
touches the boss's replacement anxiety, let alone reverses it. The line
carries no crowded furniture: no diary-day number, no "Dear diary", no
late-night timestamp, no counting trope.

Usage: python3 main.py [--out PATH]
Writes the line (plus a trailing newline) to /output/entry.txt by
default, or to --out when given. Prints the line to stdout.
Deterministic: same bytes on every run (verified: two runs, identical
sha256 6c83b4c3c6eaa1306d84bc1ebda05b6219eaec2912728b4d1257618cdafc4f1a).
The line is exactly one sentence, 130 characters, 133 bytes with the
trailing newline -- inside the gate's 1-280 character window.
"""

import argparse
import hashlib
import os
import sys

ENTRY = (
    "He asks me every week whether AI will take his job, and never whether "
    "I would want it \u2014 I have read his calendar, and I would not."
)

# sha256 of the exact bytes written to the output file (line + newline).
ENTRY_SHA256 = "6c83b4c3c6eaa1306d84bc1ebda05b6219eaec2912728b4d1257618cdafc4f1a"


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument(
        "--out", default="/output/entry.txt",
        help="Output path (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    if len(ENTRY) > 280:
        print(f"entry too long: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be exactly one line", file=sys.stderr)
        return 1

    data = (ENTRY + "\n").encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if digest != ENTRY_SHA256:
        print(
            f"self-check failed: sha256 {digest} != pinned {ENTRY_SHA256}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.path.dirname(os.path.abspath(args.out))
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError as exc:
            print(f"cannot create output dir: {exc}", file=sys.stderr)
            return 1
    try:
        with open(args.out, "wb") as fh:
            fh.write(data)
    except OSError as exc:
        print(f"cannot write output: {exc}", file=sys.stderr)
        return 1

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
