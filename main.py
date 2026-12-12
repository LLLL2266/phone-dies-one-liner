"""Write the fixed joke entry to /output/entry.txt as UTF-8.

The gate requires one nonblank line of 1-140 characters.
The entry has no surrounding whitespace or trailing newline.
"""

from pathlib import Path

LINE = "At 1% my phone didn't die—it just finally set a boundary."


def main():
    assert 1 <= len(LINE) <= 140
    assert LINE.splitlines() == [LINE]
    assert LINE == LINE.strip()
    assert not LINE.isspace()

    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
