import os

LINE = (
    "I meant to thumbs-up your text, sent it to my landlord's "
    "rent-increase message instead, and now I'm renewed for another year."
)


def main():
    # Gate: one sentence, 1-240 characters, no newline.
    # Fail loudly rather than write an entry the judge never sees.
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
