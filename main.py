"""Write one fictional Christmas gift tag (120 characters or fewer)."""

import os

LINE = (
    "To: Dad — Merry Christmas. Your credit card, cut in half. "
    "Boat No. 2, bought in July, has the other half. From: Mom"
)


def main() -> None:
    assert "\n" not in LINE, "gift tag must be a single line"
    assert 1 <= len(LINE) <= 120, f"gift tag is {len(LINE)} characters, limit is 120"
    # Keep it unmistakably a gift tag: named giver and recipient on the tag.
    assert LINE.startswith("To: Dad"), "gift tag must name its recipient"
    assert LINE.endswith("From: Mom"), "gift tag must name its giver"
    output_path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"Wrote {len(LINE)} characters to {output_path}: {LINE}")


if __name__ == "__main__":
    main()
