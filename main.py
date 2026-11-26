"""The Word You'd Delete From the Dictionary — one-word entry.

The entry is exactly one word: "Fine".

Why this word, judged against the brief's own criteria (in priority order):
1. How fast the joke lands: instantly. Everyone has said "I'm fine"
   while not fine, and everyone has heard it and known it was a lie.
2. How much of the joke comes from the word itself: all of it. The
   word IS the lie — it is the most-told lie in the English language,
   a single syllable that ends a conversation about how someone really is.
3. How fresh the pick is: not the obvious paradox ("delete") and not
   the cliche ("moist"). A word whose deletion would force honesty.

Deleting "Fine" deletes the polite fiction that ends every real
conversation. No more "I'm fine" — people would have to say something
true instead. Four letters, one lie, zero honest conversations lost
that were ever honest to begin with.
"""

import os

WORD = "Fine"


def main():
    print(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
