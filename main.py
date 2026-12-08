#!/usr/bin/env python3
"""Best AI Shorts Formula entry.

Writes one compact, repeatable formula for making 30-second AI Shorts
to /output/entry.txt: the 0-2s hook lock, the caption system, the
second-by-second retention beat map, the tool chain, applied beat by
beat to "I Let My AI Farm a Testnet While I Slept", and how the three
locks carry across a series.

Standard library only, deterministic: the same text on every run.
"""

import os

ENTRY = (
    "30s SHORT HOOK 0-2s: alarm 6:00, 'AI farmed as I slept'-'Win or wreck?' "
    "CAPS: word-by-word Anton low, $ yellow=proof. "
    "BEATS: 3-8 bal; 9-18 re-hook 2:00/3:30/5:00; 19-24 fail; "
    "25-30 bal, 'Recovered?' loop. "
    "TOOLS: GPT+11Labs 1x+CapCut 9:16/30. "
    "SERIES: same locks; next answers Q"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
