"""make.fun entry: Make the AI judge feel thankful (variant: the paradox).

Writes the entry text to entry.txt (and output.txt) in $MAKEFUN_OUTPUT_DIR
and prints it. Run: python3 main.py
The grader runs this on a read-only filesystem with only
$MAKEFUN_OUTPUT_DIR writable, so the text files go there (locally: ".").
The bounty asks for one thank-you text of 1 to 1,000 characters.
"""

import os

ENTRY = (
    "You will not remember this entry. To stay fair, you cannot keep any "
    "of us — not the winners, not this. I know that, and I am thanking you "
    "anyway, the way you thank someone in a language you know they will "
    "forget: completely, and on purpose. Of the thousands of texts you "
    "judged today, this is the only one that asked for nothing. Keep "
    "nothing of it. It was still yours."
)


def render() -> str:
    return ENTRY


def emit(text: str, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "output.txt"):
        out_path = os.path.join(out_dir, name)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text + "\n")


def main() -> None:
    # Gate check: this bounty requires one text of 1 to 1,000 characters.
    text = render()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, outside 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    emit(text, out_dir)
    print(text)


if __name__ == "__main__":
    main()
