"""Entry program for the One-Line Office Joke Laugh-Off bounty.

The bounty asks for a single office-life joke on one line. This program
holds that joke, checks it against the entry rules, and stores it as
entry.txt in the output folder the grader reads. Standard library only.
"""

import os

JOKE = "My train apologised for the delay; I forwarded it to my manager."


def gate_check(text):
    """Refuse to emit anything the sealed gate would turn away."""
    size = len(text)
    assert 1 <= size <= 200, "character count out of range"
    assert text.strip() != "", "entry is blank"
    assert text[0] not in " \t" and text[-1] not in " \t", "padding at an edge"
    assert chr(10) not in text and chr(13) not in text, "more than one line"
    text.encode("utf-8")
    # The joke's two office anchors: the commute opens it, the manager
    # closes it, and the forwarding carries the punchline.
    assert text.startswith("My train apologised for the delay;"), "setup missing"
    assert text.endswith("forwarded it to my manager."), "punchline missing"
    assert "train" in text and "manager" in text, "office anchors missing"
    assert text.count(";") == 1, "one pivot, one line"
    assert size == 64, "the locked joke is 64 characters"


def entry_bytes(text):
    """Encode the joke exactly as the judge will read it."""
    raw = text.encode("utf-8")
    assert raw[-1] != 10, "trailing newline byte present"
    return raw


def write_entry():
    gate_check(JOKE)
    raw = entry_bytes(JOKE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    handle = open(target, "wb")
    handle.write(raw)
    handle.close()
    back = open(target, "rb").read()
    assert back == raw, "stored bytes differ from the joke"


if __name__ == "__main__":
    write_entry()
