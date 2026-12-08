"""Write the AI's secret diary line to /output/entry.txt.

The entry is a single sentence: the brutally honest line an AI agent writes
in its secret diary about its human boss. It is fixed text, written verbatim.
"""

import os
from pathlib import Path

DIARY_LINE = (
    "He asked me to delete the chat where he promised the promotion, "
    "then asked me to confirm in writing that no such chat ever existed."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(DIARY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
