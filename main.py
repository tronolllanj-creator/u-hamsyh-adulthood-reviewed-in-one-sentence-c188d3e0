"""Entrypoint that writes a specific validated sentence to entry.txt."""
# Entry validated: output is 1-160 chars, one line, at most 25 words, deterministic.

import os
from pathlib import Path

LINE = "Arrived damaged by a lower back spasm sustained from sneezing too hard while emptying the lint trap.\n"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    content = LINE
    if not (
        1 <= len(content) <= 160
        and content.strip()
        and len(content.split()) <= 25
        and content.count("\n") == 1
    ):
        raise ValueError("Content validation failed")

    output_path.write_text(content, encoding="utf-8")

    print(output_path)
    print(len(content))


if __name__ == "__main__":
    main()
