#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest.

Writes one original line (<=140 chars) to /output/entry.txt,
falling back to ./output/entry.txt locally. Pure standard library.
A dying phone spends its last percent on the two things that
matter: a farewell to its charger and an urgent request to
delete the browser history before the funeral, then cuts out
mid-word, because 3% waits for no punchline.
"""
import os

TEXT = (
    "Tell my charger I loved her, delete my browser history, "
    "and whatever happens, don't let me die mid-senten—"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(TEXT + "\n")
            print(TEXT)
            print(len(TEXT))
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
