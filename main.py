"""Write the one-line recipe entry for the make.fun competition."""

import os

LINE = (
    "Miso brown-butter spaghetti: 200g spaghetti, 60g butter, "
    "1 tbsp white miso — brown butter till nutty, whisk in miso "
    "+ hot pasta water, toss till silky-glossy."
)


def check(line: str) -> None:
    """Fail loudly if the line would miss the 1-160 character gate."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-160")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    for ingredient in ("spaghetti", "butter", "white miso"):
        if ingredient not in line:
            raise ValueError(f"missing ingredient: {ingredient}")


def main() -> None:
    check(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)}-character entry to /output/entry.txt")


if __name__ == "__main__":
    main()
