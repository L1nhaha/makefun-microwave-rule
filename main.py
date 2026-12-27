"""Write one ultra-polite rule to tape above the office microwave.

The sign names the two grievances every shared kitchen knows --
splatters left behind and reheated fish -- and makes its point with
a gentle nudge and a thank-you, never with blame.
"""

from pathlib import Path

LINE = (
    "Please cover your lunch, wipe any splatters, and spare the fish its "
    "second career as office perfume -- thank you, kindest of colleagues."
)

assert 1 <= len(LINE) <= 160, len(LINE)


def main() -> None:
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path(".")
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
