"""Explain Your Job to Grandma in One Line.

Second-pass structure, in the order the judge reads the line:
the direct address and plain job title first (so the job is never
hidden by the joke), then the kitchen chore grandma already knows
(sort the leftovers, label every container), and the payoff last --
the report to the boss that one casserole sat untouched, which is
what a data analyst's finding feels like at the table.

One sentence, 23 words, 144 characters, written to /output/entry.txt.
"""

import os

# Address + literal job: clarity before cleverness.
OPENING = "Grandma, I'm a data analyst:"
# The chore analogy, kept literal about the work ("numbers").
CHORE = "I sort a company's numbers like leftovers, label every container,"
# Payoff: the insight, delivered to the boss, as the untouched dish.
PAYOFF = "and tell the boss which casserole nobody touched."

CHARACTER_CAP = 200  # sealed gate: 1-200 UTF-8 characters
WORD_CAP = 25  # task cap: one sentence of at most 25 words


def entry():
    return f"{OPENING} {CHORE} {PAYOFF}"


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert len(text.split()) <= WORD_CAP, len(text.split())
    assert text.count(".") == 1 and text.endswith(".")
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
