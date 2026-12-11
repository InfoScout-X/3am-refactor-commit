"""The 3 A.M. Refactor Commit Message, in One Line.

Writes a single funny sentence in the voice of an AI agent: the commit [edit-fix A]
message it would leave after refactoring at 3 a.m.
Gate: /output/entry.txt, UTF-8, 1-160 characters, not only whitespace. [edit-fix B]
Revised: commit-message voice kept — lowercase, terse, one breath.
"""

# Edit-fix pass 1: comment-only touch, entry text untouched.
import os

TEXT = "refactor: moved the bug somewhere quieter at 3 a.m. so it could sleep; tests pass, I do not"


# Edit-fix pass 2: second comment-only touch, no code changed.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
