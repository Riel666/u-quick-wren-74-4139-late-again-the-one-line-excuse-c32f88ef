"""Write the funniest single excuse for arriving late, one sentence under 140 characters, to /output/entry.txt.

Laugh first, believable second: everything was fine except the alarm."""

import os

LINE = "Traffic was fine, the train was fine, I was fine — then my alarm and I disagreed about what morning means."

MAX_CHARS = 140


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
