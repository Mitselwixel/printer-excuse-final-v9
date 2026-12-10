import os
from pathlib import Path

ENTRY = "The printer saw the file was named FINAL_v9_REAL_FINAL.pdf, sensed the deadline, and immediately filed for workers' compensation."


OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    """Write the locked entry text to the configured output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_FILENAME).write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
