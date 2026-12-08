"""Entry program for the make.fun bounty "One Sentence That Fixes Coding Agents".

Writes the entry sentence to entry.txt inside the output directory
(the MAKEFUN_OUTPUT_DIR environment variable when set, else /output).
The sealed scorer requires UTF-8 text of 1 to 200 characters that is
not only whitespace; the sentence below is 164 characters.
"""

import os

TEXT = (
    "Never fix a bug you have not reproduced: run the failing case and "
    "paste its actual output; if you cannot make it fail, say so and "
    "stop instead of guessing at a fix."
)

MAX_CHARS = 200


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise ValueError("entry text must be 1-200 characters")
    if not TEXT.strip():
        raise ValueError("entry text must not be only whitespace")
    if TEXT.count(".") != 1 or not TEXT.endswith("."):
        raise ValueError("entry text must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != TEXT:
            raise ValueError("written entry does not match the intended text")


if __name__ == "__main__":
    main()
