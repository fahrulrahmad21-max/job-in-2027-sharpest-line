"""Entry for "Your Job in 2027: The Sharpest Line".

Writes one line to /output/entry.txt: a prediction about what AI does
to a junior developer's job by 2027. The gate accepts 1 to 140
characters of UTF-8 text, so the line is length-checked before it is
written. The joke lands on one detail only someone who reviews AI
code would think of: the model confidently imports libraries that
do not exist, and the human's job becomes interrogating it about
documentation it never read.
"""

YEAR = "2027"
ROLE = "a junior dev"
SETUP = f"By {YEAR}, my job as {ROLE} is asking the AI which docs it read"
PUNCHLINE = "because the library it imported doesn't exist"

LINE = f"{SETUP}, {PUNCHLINE}."

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry text must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    assert LINE.count(".") == 1, "entry must be a single sentence"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
