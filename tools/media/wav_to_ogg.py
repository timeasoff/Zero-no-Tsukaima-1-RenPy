#!/usr/bin/env python3
"""
Форматтер WAV -> OGG для звуков PS2 (tools/media).

Без аргументов: берёт sfx_<ID>.wav из SOURCE/converted_resourses/sounds_wav, кроме музыки (2–32), и
пишет sfx_<ID>.ogg в game/audio/sfx рабочей игры. Уже существующие .ogg
НЕ перезаписываются (рабочие звуки menu.ogg, blow.ogg и т.д. не трогаются).

    python tools/media/wav_to_ogg.py

Опции:

    --src DIR      откуда брать WAV (по умолчанию SOURCE/original_resources/soundss/decoded)
    --out DIR      куда писать OGG (по умолчанию audio/sfx рабочей игры)
    --quality N    качество libvorbis, по умолчанию 5 (как у голосов проекта)
    --ids 57,63    только указанные ID
    --force        перезаписать уже существующие .ogg
    --dry-run      только показать план

Кодек: libvorbis -q:a N — тот же, что используется в audio_converter.py
и fix_broken_voices.py.
"""

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SRC = ROOT / "SOURCE" / "converted_resourses" / "sounds_wav"
DEFAULT_OUT = Path(r"D:\gameMake\ZnT-1\ZnT1_MEDIA\audio\sfx")
ID_RE = re.compile(r"^sfx_(\d{4})\.wav$", re.I)


def convert_one(src: Path, dst: Path, quality: int) -> bool:
    tmp = dst.with_name(dst.name + ".tmp.ogg")
    cmd = ["ffmpeg", "-hide_banner", "-v", "error", "-i", str(src),
           "-c:a", "libvorbis", "-q:a", str(quality), str(tmp), "-y"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode or not tmp.exists():
        print("  ОШИБКА %s: %s" % (src.name, r.stderr.decode("utf-8", "replace")[:100]))
        if tmp.exists():
            tmp.unlink()
        return False
    os.replace(tmp, dst)
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", type=Path, default=DEFAULT_SRC)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--quality", type=int, default=5)
    ap.add_argument("--ids", default=None)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not args.src.is_dir():
        raise SystemExit("Нет папки с WAV: %s" % args.src)

    ids = None
    if args.ids:
        ids = {int(x.strip()) for x in args.ids.split(",") if x.strip()}

    files = []
    for p in sorted(args.src.glob("*.wav")):
        m = ID_RE.match(p.name)
        if not m:
            continue
        sid = int(m.group(1))
        if 2 <= sid <= 32:  # Already shipped as bgm/t1.ogg through t31.ogg.
            continue
        if ids is not None and sid not in ids:
            continue
        files.append((sid, p))

    print("WAV: %d  out=%s  q=%d  %s" %
          (len(files), args.out, args.quality,
           "DRY-RUN" if args.dry_run else "ЗАПИСЬ"))
    if not args.dry_run:
        args.out.mkdir(parents=True, exist_ok=True)

    ok = skipped = 0
    total_in = total_out = 0
    for sid, src in files:
        dst = args.out / ("sfx_%04d.ogg" % sid)
        if dst.exists() and not args.force:
            print("  %04d пропуск (уже есть %s)" % (sid, dst.name))
            skipped += 1
            continue
        total_in += src.stat().st_size
        if args.dry_run:
            print("  %04d -> %s" % (sid, dst.name))
            continue
        if convert_one(src, dst, args.quality):
            total_out += dst.stat().st_size
            print("  %04d -> %s  %.0f КБ" % (sid, dst.name, dst.stat().st_size / 1024))
            ok += 1

    print("-" * 60)
    print("Готово: %d создано, %d пропущено" % (ok, skipped))
    if total_in and total_out:
        print("Размер: %.1f MB WAV -> %.1f MB OGG (-%.0f%%)" %
              (total_in / 1048576, total_out / 1048576,
               (1 - total_out / total_in) * 100))


if __name__ == "__main__":
    main()
