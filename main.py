"""Entry for "Your Job in 2027: The Sharpest Line".

Writes one line to /output/entry.txt: a prediction about what AI does
to a junior developer's job by 2027. The gate accepts 1 to 140
characters of UTF-8 text.
"""

LINE = "By 2027, my job as a junior dev is asking the AI which docs it read, because the library it imported doesn't exist."

MAX_CHARS = 140


def main():
    assert 1 <= len(LINE) <= MAX_CHARS
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
