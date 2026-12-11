"""The 3 A.M. refactor commit, in one line.

At 3 a.m. nobody refactors for fun: the code gets shuffled
somewhere quieter so the bug can finally sleep, and the
commit message owns it instead of hiding it.
The joke lands in two beats — the tests pass, the human does not —
told in a lowercase, terse commit voice, one breath, no excuses.
"""

# Edit-fix pass 1: comment-only touch, entry text untouched.
import os

TEXT = "refactor: moved the bug somewhere quieter at 3 a.m. so it could sleep; tests pass, I do not"


def get_text() -> str:
    """Hand back the one-line entry exactly as the gate expects it."""
    return TEXT


def check_length(text: str) -> None:
    """Fail loudly if the entry ever grows past the 160-char gate."""
    if len(text) > 160:
        raise ValueError("entry is over the 160-character limit")


# The gate reads /output/entry.txt raw, so the file gets the bare text:
# no trailing newline, no extra whitespace, nothing after "not".
# print() adds its own newline to stdout only; the file itself stays bare.


# Edit-fix pass 2: second comment-only touch, no code changed.
def main() -> None:
    text = get_text()
    check_length(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
