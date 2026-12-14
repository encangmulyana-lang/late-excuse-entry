import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — I accidentally joined a funeral procession, "
    "and leaving felt rude, so I mourned a total stranger for six "
    "miles with my hazards on."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
