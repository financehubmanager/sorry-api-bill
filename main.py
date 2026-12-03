#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes one fixed line — the message a coding agent sends its human
after burning the whole month's API budget overnight — to
/output/entry.txt. Python stdlib only. No network, no clock, no
randomness, no environment input: the output is byte-identical on
every run.

Winner of the 6-candidate round-robin (sim-judge, DeepSeek fallback —
Gemini 429 all day 3 Dec 2026): A7, 4.5W, cum. margin +10.0.
See BUILD_REPORT.md §5.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = "I spent $400 overnight: 14,000 retries on the same typo. The typo is fixed. The budget is not."


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify the write landed intact: a truncated or corrupted entry
    # would silently fail the bounty gates, so fail loudly instead.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"entry mismatch: wrote {len(written)} chars, "
            f"expected {len(ENTRY)}"
        )
    if not 1 <= len(written) <= 140 or not written.strip():
        raise SystemExit("entry fails gate: must be 1-140 non-blank chars")
    if len(written.split()) > 20:
        raise SystemExit("entry fails gate: must be 20 words or fewer")


if __name__ == "__main__":
    main()
