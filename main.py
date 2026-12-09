"""The Funniest Lazy One-Liner.

One joke, a single line about being lazy. The laugh comes from
escalation: a standing desk bought to defeat laziness, defeated in
turn by a stool, then by a cushion for the stool - laziness winning
three rounds in a row. Fresh, specific, tight, in a likably lazy
voice, no stock procrastination gag.

Judge brief (comedy-club judge, stand-up ear): (1) a one-liner about
being lazy that reads as a joke; (2) the laugh lands - a twist or
observation about laziness that pays off; (3) fresh, not a joke heard
a hundred times; (4) tight wording, every word toward the laugh;
(5) a likably lazy voice, not a try-hard quip. Gate: 1-200 chars.
"""

import os

ENTRY = "I bought a standing desk, then a stool for it, then a cushion for the stool."


def main() -> None:
    # Gate self-check: 1-200 chars, not only whitespace, one sentence
    # (a single terminal period) - RULES.txt gate.
    assert 1 <= len(ENTRY) <= 200, "entry outside 1-200 char gate"
    assert ENTRY.strip(), "entry is only whitespace"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
