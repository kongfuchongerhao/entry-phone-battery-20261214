"""What your phone battery really thinks of you, in one line."""

import os

BEATS = ("At 1% I'm not dying, I'm rationing", "and you just opened the camera.")
ENTRY = " - ".join(BEATS)


def main() -> None:
    assert ENTRY.count("\n") == 0
    assert 40 <= len(ENTRY.encode("utf-8")) <= 90
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
