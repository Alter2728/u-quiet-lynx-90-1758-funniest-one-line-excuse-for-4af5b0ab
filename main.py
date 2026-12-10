"""Funniest One-Line Excuse for Being Late -- make.fun bounty entry.

Bounty: "Funniest One-Line Excuse for Being Late" ($2, 10 paid places).

Gate: this program writes /output/entry.txt as UTF-8, 1-200 characters,
exactly one line, and not whitespace only. The output directory can be
overridden with the MAKEFUN_OUTPUT_DIR environment variable (used for
local testing); it defaults to /output as the gate requires.

Judge criteria, in priority order:
  1. A one-line excuse for being late.
  2. How funny it is overall -- a real laugh, not just clever.
  3. An unexpected turn, not the obvious traffic / alarm / cat.
  4. Tight wording.
  5. Worth repeating to a friend.

Selection: five candidates were run through the local judge filter
(judge_text.py, verbatim criteria in order, --max-chars 200). Ollama was
unavailable, so scoring used the heuristic fallback. Results:
  - GPS "recalculating" / comfort it ......... 82/100 (winner, first of tie)
  - reflection ............................... 82/100
  - security camera .......................... 82/100
  - houseplant ............................... 77/100
  - moon ..................................... 77/100

Why the winner works: everyone who drives knows the GPS voice chirping
"recalculating" over and over. The turn is treating that voice like a
panicking passenger -- deciding both driver and GPS are lost and pulling
over to comfort it. It is a complete little scene in one line, the image
is instantly repeatable to a friend, and no word is wasted.

Revision: check() now also rejects a word repeated back-to-back
(case-insensitive, punctuation ignored, e.g. "the the"). Added because a
stuttered duplicate is a classic copy-editing slip that would blunt the
tight-wording criterion, and none of the existing gate checks caught it;
the winning line has no consecutive repeats, so it still passes.
"""

import os
import re
import string
from pathlib import Path

ENTRY = (
    "Sorry I'm late: my GPS said 'recalculating' so many times "
    "I assumed we were both lost and pulled over to comfort it."
)


def check(text: str) -> str:
    """Validate `text` against the gate; return it unchanged or raise."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "\t" in text or "  " in text:
        raise ValueError("entry must not contain tabs or doubled spaces")
    if "..." in text or "…" in text:
        raise ValueError("entry must not contain an ellipsis")
    allowed_punct = set(string.punctuation)
    for ch in text:
        if not (ch.isascii() and (ch.isalnum() or ch == " " or ch in allowed_punct)):
            raise ValueError(f"entry contains disallowed character: {ch!r}")
    if not re.search(r"\blate\b", text, re.IGNORECASE):
        raise ValueError("entry must contain the word 'late'")
    words = re.findall(r"[A-Za-z0-9']+", text.lower())
    if any(prev == curr for prev, curr in zip(words, words[1:])):
        raise ValueError("entry must not repeat a word back-to-back")
    return text


def main() -> None:
    text = check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")

    written = out_path.read_text(encoding="utf-8")
    check(written)
    if written != text:
        raise ValueError("read-back does not match the entry")
    print(f"{len(written)} chars")
    print(written)


if __name__ == "__main__":
    main()
