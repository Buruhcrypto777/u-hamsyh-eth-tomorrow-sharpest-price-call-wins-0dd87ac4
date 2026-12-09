"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH price call for the next trading day to
/output/entry.txt. Pure Python 3.13 standard library only; the output is
fully deterministic.
"""

import os
import re

# The call: direction DOWN toward the 24h low, one catalyst (extreme fear,
# Fear & Greed Index 7, after the Dec 8 high was rejected), and one exact
# invalidation level (a daily close above the rejected Dec 8 high).
CALL = (
    "ETH drops to $1,407 tomorrow as extreme fear (index 7) drives the "
    "slide after the $1,467 rejection. "
    "Wrong if ETH closes above $1,467, the Dec 8 high."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

PRICE_PATTERN = re.compile(r"\$\d[\d,]*")
SENTENCE_SPLIT = re.compile(r"\.\s*")


def sentence_count(call):
    """Number of sentences in the call (period-terminated segments)."""
    return len([s for s in SENTENCE_SPLIT.split(call.strip()) if s])


def price_levels(call):
    """All $ price levels named in the call, in order."""
    return PRICE_PATTERN.findall(call)


def validate_call(call):
    """Check the call meets the competition gate before writing it."""
    if not call or not call.strip():
        raise ValueError("call must not be empty or only whitespace")
    if not 1 <= len(call) <= 240:
        raise ValueError(
            "call must be 1-240 characters, got %d" % len(call)
        )
    n_sentences = sentence_count(call)
    if not 1 <= n_sentences <= 2:
        raise ValueError(
            "call must be 1-2 sentences, got %d" % n_sentences
        )
    prices = price_levels(call)
    if len(prices) < 2:
        raise ValueError(
            "call must name a $ target price and a $ invalidation price"
        )
    if prices[0] == prices[-1]:
        raise ValueError(
            "target price and invalidation price must differ"
        )
    return call


def main():
    call = validate_call(CALL)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(call)


if __name__ == "__main__":
    main()
