#!/usr/bin/env python3
"""
Раскодирует PS2-звуки SOUND_ID.BIN (*.STV) в WAV, названные по ID.

ПАРАМЕТРЫ (подобраны по рабочим звукам игры, correlation 0.997-0.9997):
    PSX ADPCM (Sony SPU), 16-байтовые кадры, 28 сэмплов на кадр,
    scale = 20 - shift_from_header, младший полубайт первым,
    стерео interleave = 0x1000 байт, sample_rate = 44100 Гц.

    ВАЖНО: в .stv.txth указаны interleave=0x800 и 48000 Гц — это НЕВЕРНО.
    ffmpeg -f vag тоже не подходит (он ждёт 128-байтовые кадры) — отсюда
    «заикающиеся» звуки. Используется собственный декодер psx_adpcm.c.

Имена: sfx_<ID>.wav, где ID — десятичное число из имени STV.
Например SOUND_ID.BIN_00000039.STV -> sfx_0057.wav.

Использование:
    python tools/media/decode_sfx_stv.py             # декодировать всё
    python tools/media/decode_sfx_stv.py --ids 57,63 # только нужные ID
    python tools/media/decode_sfx_stv.py --dry-run   # посмотреть список
    python tools/media/decode_sfx_stv.py --src DIR --out DIR

Требования: gcc (для сборки psx_adpcm.c) и Python 3.
Отчёт: reports/sfx_decode.md
"""

import argparse
import math
import os
import re
import shutil
import struct
import subprocess
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DEFAULT_SRC = Path(
    r"D:\gameMake\ZnT-1\ZNT_DECODING\PS2_GAME\OriginalFiles\decoding\unpacked\SOUND_ID.BIN"
)
DEFAULT_OUT = ROOT / "ps2_source" / "sounds" / "decoded"
REPORT = ROOT / "reports" / "sfx_decode.md"

BLOCK = 0x1000  # реальный interleave, подобран по эталонным звукам
RATE = 44100
STV_RE = re.compile(r"SOUND_ID\.BIN_([0-9A-Fa-f]{8})\.STV$", re.I)


def build_decoder():
    """Собирает psx_adpcm.c -> psx_adpcm.exe (если ещё нет или исходник свежее)."""
    src = HERE / "psx_adpcm.c"
    exe = HERE / ("psx_adpcm.exe" if os.name == "nt" else "psx_adpcm")
    if exe.exists() and exe.stat().st_mtime >= src.stat().st_mtime:
        return exe
    gcc = shutil.which("gcc") or shutil.which("cc")
    if not gcc:
        raise SystemExit("Нужен gcc для сборки psx_adpcm.c (добавьте gcc в PATH)")
    subprocess.run([gcc, "-O2", "-o", str(exe), str(src)], check=True)
    print("собран декодер:", exe)
    return exe


def raw_to_wav(raw_path: Path, dst: Path, rate: int):
    pcm = raw_path.read_bytes()
    n = len(pcm) // 4
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(dst.name + ".tmp")
    with wave.open(str(tmp), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(rate)
        chunk = bytearray()
        for i in range(n):
            chunk += pcm[i * 4:i * 4 + 4]
            if len(chunk) >= 4_000_000:
                w.writeframes(chunk)
                chunk = bytearray()
        if chunk:
            w.writeframes(chunk)
    os.replace(tmp, dst)
    # RMS по началу — чтобы отличать тишину от звука
    step = max(1, n // 100000)
    vals = struct.unpack("<%dh" % min(100000, n),
                         pcm[:min(100000, n) * 2])
    return n, math.sqrt(sum(v * v for v in vals) / max(1, len(vals)))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", type=Path, default=DEFAULT_SRC)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--ids", default=None, help="через запятую: 57,63,82")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not args.src.is_dir():
        raise SystemExit("Нет папки с STV: %s" % args.src)

    ids = None
    if args.ids:
        ids = {int(x.strip()) for x in args.ids.split(",") if x.strip()}

    files = []
    for p in sorted(args.src.glob("*.STV")):
        m = STV_RE.match(p.name)
        if not m:
            continue
        sid = int(m.group(1), 16)
        if ids is not None and sid not in ids:
            continue
        files.append((sid, p))

    print("STV: %d  interleave=0x%X  rate=%d  out=%s  %s" %
          (len(files), BLOCK, RATE, args.out,
           "DRY-RUN" if args.dry_run else "ЗАПИСЬ"))
    if args.dry_run:
        for sid, p in files:
            print("  %04d -> sfx_%04d.wav" % (sid, sid))
        return

    exe = build_decoder()
    tmpdir = args.out / "_tmp"
    tmpdir.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Декодирование SOUND_ID.BIN -> WAV по ID",
        "",
        "Источник: `%s`" % args.src,
        "Параметры: PSX ADPCM, interleave 0x1000, 44100 Гц, стерео. "
        "Проверено по рабочим звукам: correlation 0.997–0.9997 "
        "(ID 2↔t1, 3↔t2, 4↔t3, 5↔t4, 7↔t6, 8↔t7).",
        "Выход: `%s`" % args.out,
        "",
        "| id | STV | WAV | размер STV | сэмплов/канал | длительность | RMS |",
        "|---:|---|---|---:|---:|---:|---:|",
    ]
    ok = 0
    for sid, p in files:
        raw = tmpdir / ("s%d.raw" % sid)
        r = subprocess.run([str(exe), str(p), str(raw), str(BLOCK)],
                           capture_output=True, text=True)
        if r.returncode or not raw.exists():
            print("  %04d ОШИБКА декодирования" % sid)
            lines.append("| %d | %s | — | %d | — | — | error |" %
                         (sid, p.name, p.stat().st_size))
            continue
        dst = args.out / ("sfx_%04d.wav" % sid)
        n, rms = raw_to_wav(raw, dst, RATE)
        raw.unlink()
        ok += 1
        print("  %04d -> %s  %.2f c  RMS %.0f" %
              (sid, dst.name, n / float(RATE), rms))
        lines.append("| %d | %s | %s | %.1f MB | %d | %.2f c | %.0f |" %
                     (sid, p.name, dst.name, p.stat().st_size / 1048576,
                      n, n / float(RATE), rms))
    try:
        tmpdir.rmdir()
    except OSError:
        pass

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Готово: %d/%d, отчёт %s" % (ok, len(files), REPORT))


if __name__ == "__main__":
    main()
