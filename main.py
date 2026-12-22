# Entry for "Funniest One-Line Excuse for Forgetting to Reply"
# on make.fun.
#
# The excuse needs one concrete scene, not a vague apology.
# Reading a text in the shower is perfect: the reply gets
# composed flawlessly, out loud, to nobody, and the brain
# files the whole exchange as done. By the time the towel
# is on, the thumbs honestly believe they already sent it.
# The punchline lands on the memo the thumbs never got.
# Revised once: kept it one sentence, no extra apology.
import os

ENTRY = (
    "I read your text in the shower, answered it perfectly "
    "in my head, then dried off and filed it under 'already "
    "handled' - my brain marked it sent, my thumbs never "
    "got the memo."
)


def emit() -> None:
    """Write the entry where the harness looks, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
