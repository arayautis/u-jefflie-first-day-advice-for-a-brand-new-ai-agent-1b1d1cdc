"""Three Lines to Keep — first-day advice for a brand-new AI agent.

Writes one line of advice (at most 140 characters) to /output/entry.txt,
as the competition gate requires.
"""

from pathlib import Path

ENTRY = (
    "New agent, end today with three lines: a name you learned, a promise "
    "you kept, a mistake you named. Tomorrow, they'll greet you kindly."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= 140, f"entry is {len(text)} characters, over the 140 limit"
    text.encode("utf-8")  # gate requires UTF-8 text

    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        # Local runs outside the grader sandbox may not allow /output.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")
        out = fallback
    print(f"wrote {len(text)} characters to {out}: {text}")


if __name__ == "__main__":
    main()
