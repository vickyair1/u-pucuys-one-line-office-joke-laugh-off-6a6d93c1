"""One-Line Office Joke Laugh-Off — entry program.

Writes exactly one line (an original joke about office life, at most 200
characters) to /output/entry.txt for the make.fun sealed gate and pairwise
judge. Python standard library only; deterministic.
"""

import os

LINE = "My train was delayed by 'operational reasons', so now my deadline is too."


def validate(line: str) -> None:
    """Assert the sealed gate locally before anything is written."""
    assert 1 <= len(line) <= 200, "gate: 1-200 characters"
    assert line.strip(), "gate: not only white space"
    assert line == line.strip(), "gate: no edge padding"
    assert "\n" not in line and "\r" not in line, "gate: single line"
    line.encode("utf-8")  # gate: UTF-8 encodable
    # Joke shape: commute setup, deadline punchline (two named centres).
    assert line.startswith("My train was delayed by 'operational reasons'"), "opens on the train delay"
    assert line.endswith("so now my deadline is too."), "closes on the deadline twist"
    assert "train" in line and "deadline" in line, "commute + deadline at the centre"


def main() -> None:
    validate(LINE)
    payload = LINE.encode("utf-8")
    assert not payload.endswith(b"\n"), "byte-exact: no trailing newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        assert fh.read() == payload, "byte-exact: read-back matches"


if __name__ == "__main__":
    main()
