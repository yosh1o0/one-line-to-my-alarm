"""One line you say to your alarm clock (<=160 chars)."""
import os

LINE = (
    "Nine minutes. That's it. Tomorrow-me rises at six, no snooze, makes "
    "the bed, forgives you \u2014 take it up with him, he's the responsible one."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"{len(LINE)} chars")


if __name__ == "__main__":
    main()
