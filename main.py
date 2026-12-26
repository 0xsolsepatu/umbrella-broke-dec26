"""One-sentence excuse from an umbrella that flipped in a downpour."""

from pathlib import Path

ENTRY = (
    "You checked the weather app, saw 90% rain, and still wore suede "
    "shoes and a white interview shirt, so I flipped to make sure at "
    "least one of us was dressed for the consequences."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
