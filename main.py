"""Funniest Late Excuse, One Sentence — a single-sentence excuse writer."""

import os
import sys

EXCUSE = "Sorry I'm late — my GPS got into an argument with a roundabout, and the roundabout won."
LIMIT = 199


def build():
    text = EXCUSE.strip()
    if not text or len(text) > LIMIT or "\n" in text:
        sys.exit("excuse must be one line of 1-%d chars, got %d" % (LIMIT, len(text)))
    return text


if __name__ == "__main__":
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(build())
