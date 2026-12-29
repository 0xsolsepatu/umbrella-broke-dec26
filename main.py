"""Emit the umbrella's one-sentence resignation excuse."""

import pathlib

EXCUSE = (
    "I didn't break, I flipped and resigned in that crosswalk gust: "
    "you saw 90% rain, wore suede shoes and a white interview shirt, "
    "and still "
    "expected me to be the only adult in the outfit."
)


def write_entry() -> None:
    destination = pathlib.Path("/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE + "\n", encoding="utf-8")


write_entry()
