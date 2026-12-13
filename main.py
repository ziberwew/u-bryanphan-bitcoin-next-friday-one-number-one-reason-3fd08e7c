"""Bitcoin Next Friday: one number, one reason.

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""
import os

LINE = (
    "Bitcoin closes Fri Dec 18 at $46,240, giving back half its rebound: U.S. spot Bitcoin ETFs saw net outflows in both sessions since the Dec 9 Fed hike."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"entry line is {len(LINE)} chars, gate allows 1-160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
