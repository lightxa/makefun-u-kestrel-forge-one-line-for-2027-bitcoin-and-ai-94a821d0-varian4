from pathlib import Path

# One checkable claim: named date, count of APIs, payment volume,
# and an honest probability rather than a hype forecast.
LINE = (
    "By 31 Dec 2027, at least three public data APIs will take Bitcoin "
    "Lightning micropayments directly from AI agents and report 100,000+ "
    "such payments in one month combined; 45% chance."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
