#!/usr/bin/env python3
"""Print one home-recipe line: a dish plus the trick that makes it taste like home."""

import os


def build_entry() -> str:
    dish = "Nasi liwet rumahan"
    trick = (
        "beras dimasak dengan santan gurih, daun salam, dan serai geprek, "
        "lalu ditutup daun pisang 10 menit setelah matang"
    )
    payoff = "wanginya nembus tembok, tetangga pura-pura numpang lewat"
    return f"{dish}: {trick} — {payoff}."


def main() -> None:
    entry = build_entry()
    assert "\n" not in entry, "entry must be a single line"
    assert len(entry) <= 200, f"entry too long: {len(entry)} characters"
    print(entry)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(entry + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
