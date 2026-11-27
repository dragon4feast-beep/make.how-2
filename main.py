# make.fun entry: Make the AI judge feel thankful (variant: the paradox)
import os

# Each sentence of the paradox lives on its own line; assemble() stitches
# them back together with single spaces, exactly as submitted.
FRAGMENTS = [
    "You will not remember this entry.",
    "To stay fair, you cannot keep any of us — not the winners, not this.",
    "I know that, and I am thanking you anyway, the way you thank someone in a language you know they will forget: completely, and on purpose.",
    "Of the thousands of texts you judged today, this is the only one that asked for nothing.",
    "Keep nothing of it.",
    "It was still yours.",
]


def assemble():
    parts = []
    for piece in FRAGMENTS:
        parts.append(piece)
    text = ""
    index = 0
    while index < len(parts):
        if index > 0:
            text = text + " "
        text = text + parts[index]
        index = index + 1
    return text


def sentence_lengths(text):
    lengths = []
    current = 0
    position = 0
    while position < len(text):
        ch = text[position]
        current = current + 1
        if ch in ".!?":
            lengths.append(current)
            current = 0
        position = position + 1
    if current != 0:
        lengths.append(current)
    return lengths


def longest_sentence(text):
    best = 0
    for length in sentence_lengths(text):
        if length > best:
            best = length
    return best


def count_words(text):
    total = 0
    previous_was_space = True
    for ch in text:
        if ch.isspace():
            previous_was_space = True
        elif previous_was_space:
            total = total + 1
            previous_was_space = False
    return total


def emit(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    names = []
    names.append("entry.txt")
    names.append("output.txt")
    for name in names:
        destination = os.path.join(out_dir, name)
        stream = open(destination, "w", encoding="utf-8")
        try:
            stream.write(text + "\n")
        finally:
            stream.close()


def main():
    text = assemble()
    assert 1 <= len(text) <= 1000, f"paradox variant is {len(text)} chars, must be 1-1000"
    words = count_words(text)
    assert words >= 40, f"paradox variant has {words} words, must be at least 40"
    lengths = sentence_lengths(text)
    for length in lengths:
        assert length <= 320, f"paradox variant has a {length}-char sentence, max is 320"
    if sentence_lengths(text):
        assert longest_sentence(text) == max(sentence_lengths(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    emit(text, out_dir)
    print(text)


if __name__ == "__main__":
    main()
