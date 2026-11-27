"""One Word for Your Wi-Fi — make.fun entry.

Writes a single word describing the entrant's Wi-Fi to
/output/entry.txt. The gate requires UTF-8 text of 1 to 20
characters, not only white space.
"""

import os

WORD = "Ghosting"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = WORD
    assert 1 <= len(text) <= 20, "word must be 1-20 characters"
    assert text.strip(), "word must not be only white space"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    verify_output(path, text)


def verify_output(path, expected):
    with open(path, "rb") as f:
        raw = f.read()
    got = raw.decode("utf-8")
    assert got == expected, "output mismatch after write"
    assert 1 <= len(got) <= 20, "word must be 1-20 characters"
    assert got.strip(), "word must not be only white space"
    print(f"verified {len(raw)} bytes, byte-identical")


if __name__ == "__main__":
    main()
