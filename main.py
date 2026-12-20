"""The broccoli is still awake: a toddler stalls on vegetables.

Revision note: tree eyes keep the vegetable alive and watching, so
waiting is framed as politeness, not refusal.
"""

import os

STALL = "I can't eat the broccoli yet, it's still awake and looking at me with its tree eyes."


def main() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    dest = os.path.join(target_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8") as out:
        out.write(STALL + "\n")
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    main()
