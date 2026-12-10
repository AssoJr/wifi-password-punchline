#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
Deterministic and offline: same bytes every run, no network, no dependencies.
"""
from pathlib import Path

# The joke: a password nobody can ask for twice. Grandma turned the router
# into a family-history exam, so every guest pays for internet with a mystery.
LINE = (
    "Grandma set the Wi-Fi password to Grandpa's birthday, so every guest "
    "must solve a family mystery just to check email."
)

GATE_MIN, GATE_MAX = 1, 140


def main() -> None:
    text = LINE.strip() + "\n"
    assert "\n" not in LINE, "entry must be a single line"
    assert GATE_MIN <= len(LINE) <= GATE_MAX, (
        f"entry is {len(LINE)} chars, gate is {GATE_MIN}-{GATE_MAX}"
    )
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        pass  # local run without /output: stdout below is the entry
    print(text, end="")


if __name__ == "__main__":
    main()
