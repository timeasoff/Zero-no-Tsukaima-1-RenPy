"""Install the curated PS2 catalogue. Existing media are never overwritten."""
import csv
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GAME = ROOT / "RENPY_GAME/game"
IMAGES = GAME / "images"
SOURCE = ROOT / "SOURCE/converted_resourses/images"
TABLE = ROOT / "WORKFLOW/references/ps2_images.csv"


def digest(path):
    return hashlib.sha256(path.read_bytes()).digest()


def install():
    assets = {}
    copies = {}
    with TABLE.open(encoding="utf-8-sig") as src:
        for row in csv.DictReader(src):
            kind, name = row["kind"], row["image"]
            original = None
            if row["original"]:
                folder = "characters" if kind == "chara" else kind
                source = SOURCE / folder / row["original"]
                original = "original/" + kind + "/" + source.name
                copies[source] = IMAGES / original
            if not name:
                continue
            if name in assets or not (IMAGES / row["upscale"]).is_file():
                raise ValueError(row)
            assets[name] = [row["upscale"], original]
    available = {p for p in SOURCE.rglob("*") if p.suffix.lower() == ".png"}
    if available != set(copies):
        raise ValueError("Check catalogue against source PNGs", available ^ set(copies))
    for source, target in copies.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            shutil.copyfile(source, target)
        if digest(source) != digest(target):
            raise ValueError("Different content", target)
    index = GAME / "ps2_images.json"
    text = "{\n" + ",\n".join("  " + json.dumps(k) + ": " + json.dumps(v)
                              for k, v in sorted(assets.items())) + "\n}\n"
    index.write_text(text, encoding="utf-8")
    print(len(copies), "originals verified,", len(assets), "named assets")


if __name__ == "__main__":
    install()
