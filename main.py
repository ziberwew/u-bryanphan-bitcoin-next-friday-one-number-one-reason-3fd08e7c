"""Bitcoin Next Friday: one number, one reason.

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""
import os

LINE = (
    "Bitcoin closes Fri Dec 18 at $46,240, giving back half its rebound: U.S. spot Bitcoin ETFs saw net outflows in both sessions since the Dec 9 Fed hike."
)


OUTPUT_FILENAME = "entry.txt"
TEMP_FILENAME = ".entry.txt.tmp"
MAX_LINE_CHARS = 160
DEFAULT_OUTPUT_DIR = "/output"


def write_entry(out_dir: str) -> str:
    """Atomically write LINE to entry.txt inside out_dir; return its path."""
    assert 1 <= len(LINE) <= MAX_LINE_CHARS, (
        f"entry line is {len(LINE)} chars, gate allows 1-{MAX_LINE_CHARS}"
    )
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, TEMP_FILENAME)
    final_path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp_path, final_path)
    return final_path


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))


if __name__ == "__main__":
    main()
