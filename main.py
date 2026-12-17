"""Write Grandma's one-line text to /output/entry.txt."""

from pathlib import Path

# Draft candidates considered (voice, guilt-trip, tech confusion, emoji misuse):
# - soup going to waste if nobody visits on Sunday
# - a skull emoji accidentally added to a birthday text
# - Alexa playing the wrong song instead of calling a grandchild
# - a cousin the doctor, invoked purely for comparison
# - bingo ladies, casseroles, and a grandchild who never calls
LINE = (
    "Hi sweetie, you never call so I told the bingo ladies you died. "
    "Now they bring me casseroles. Keep it up 💔"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
