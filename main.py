"""Entrypoint for Make.fun news-image-20261204: writes /output/entry.png."""

from pathlib import Path
import shutil


def write_entry(destination: Path) -> None:
    """Copy the pre-rendered 1024x768 world.png to the target output path."""
    source = Path(__file__).resolve().parent / "world.png"
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    write_entry(Path("/output/entry.png"))
