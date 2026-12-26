"""Build paginated contact sheets from timestamped ZNT_SHOTS captures with ImageMagick."""
import argparse
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("prefix", help="e.g. six_")
    args = parser.parse_args()
    files = sorted(p for p in args.folder.glob("*.png")
                   if p.stem.startswith(args.prefix) and p.stem[len(args.prefix):].isdigit())
    if not files:
        parser.error("No timestamped PNG captures")
    files.sort(key=lambda p: int(p.stem[len(args.prefix):]))
    for i in range(0, len(files), 36):
        output = args.folder / f"{args.prefix}sheet-{i // 36 + 1:03}.jpg"
        subprocess.run(["magick", "montage", "-background", "#202124", "-fill", "white",
                        "-pointsize", "13", "-label", "%t", *files[i:i+36],
                        "-tile", "6x", "-geometry", "256x144+2+3", output], check=True)
        print(output)


if __name__ == "__main__":
    main()
