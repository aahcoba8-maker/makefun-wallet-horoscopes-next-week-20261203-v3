#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — v3 (bounce-trap).

Writes one horoscope line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it).

The sentence (17 words, 95 characters, one line, UTF-8):
  Next week your wallet bounces 12%, just enough to talk you into holding
  through the next crash.

Anchors (verified 5 Dec 2026 ~04:05 WIB, build time):
  - BTC $48,711, -7.2% in 24h: a crash week, down from ~$59-60k. The
    horoscope's "bounce" is the trap — a small recovery that talks the
    holder into staying for the next crash.
  - The 12% is fake-precision horoscope voice: a bounce of that size would
    put BTC near $54,500, a recovery that reclaims nothing that matters.

Stdlib only. No network, no secrets, no input files.

Final: round 3 of 3, 5 Dec 2026 19:05 WIB.
"""

import os

SENTENCE = (
    "Next week your wallet bounces 12%, just enough to talk you into "
    "holding through the next crash."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-140 UTF-8 characters, one line,
    # at most 20 words.
    assert 1 <= len(SENTENCE) <= 140, f"sentence is {len(SENTENCE)} chars"
    assert len(SENTENCE.split()) <= 20, "sentence is over 20 words"
    assert SENTENCE.strip() == SENTENCE, "no leading/trailing whitespace"
    assert "\n" not in SENTENCE, "sentence must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"wrote {len(SENTENCE)} chars to {path}")


if __name__ == "__main__":
    main()
