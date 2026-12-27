"""Forty-Seven Beans Filed Complaints: the coffee machine speaks."""

import os
from pathlib import Path

ENTRY = (
    "I ground 47 beans at 6:12 and every one filed a noise "
    "complaint, so I am dripping slowly until the grinder's "
    "union rep, Brenda, returns your call."
)


def main() -> None:
    # Bounty gate: UTF-8 text of 1 to 160 characters.
    assert 120 <= len(ENTRY.encode("utf-8")) <= 160, len(ENTRY)
    assert "Brenda" in ENTRY and "47 beans" in ENTRY and "6:12" in ENTRY
    assert "\n" not in ENTRY, "one line only"
    # Machine voice throughout: beans and grinder do the talking,
    # and Brenda the union rep is the twist in the final clause.
    assert ENTRY.startswith("I ground 47 beans")
    assert ENTRY.endswith("returns your call.")
    assert ENTRY.index("noise complaint") < ENTRY.index("union rep")
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    # No stock Monday excuses: the machine never says it hates
    # Mondays or needs warming up; the beans did this to it.
    assert "hate" not in ENTRY.lower() and "warming" not in ENTRY.lower()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
