#!/usr/bin/env python3
"""
Раскодирует PS2-звуки SOUND_ID.BIN (*.STV) в обычные WAV, названные по ID.

Формат SOUND_ID.BIN: стерео PSX ADPCM (VAG),.channel-interleave = 0x800 байт,
sample_rate = 48000 (параметры из .stv.txth проекта). vgmstream в этом окружении
TXTH не применяет, поэтому декодируем через ffmpeg -f vag:
  чётные блоки 0x800 -> левый канал, нечётные -> правый, затем интерливим.

Имена: sfx_<ID>.wav, где ID — десятичное число из имени STV
(SOUND_ID.BIN_00000002.STV -> sfx_0002.wav). Так любой файл можно сразу
сопоставить с номером звука в исходнике и с местом вызова в скрипте.

Использование:

    python tools/media/decode_sfx_stv.py            # раскодировать всё
    python tools/media/decode_sfx_stv.py --dry-run  # только посмотреть список
    python tools/media/decode_sfx_stv.py --ids 2,3,7
    python tools/media/decode_sfx_stv.py --src DIR --out DIR --rate 48000

Отчёт: reports/sfx_decode.md (ID, размер, длительность, RMS, подсказка по имени).
"""

import argparse
import math
import os
import re
import struct
import subprocess
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SRC = Path(
    r"D:\gameMake\ZnT-1\ZNT_DECODING\PS2_GAME\OriginalFiles\decoding\unpacked\SOUND_ID.BIN"
)
DEFAULT_OUT = ROOT / "ps2_source" / "sounds" / "decoded"
REPORT = ROOT / "reports" / "sfx_decode.md"

BLOCK = 0x800  # interleave between L/R channels
STV_RE = re.compile(r"SOUND_ID\.BIN_([0-9A-Fa-f]{8})\.STV$", re.I)


def decode_one(stv: Path, dst: Path, rate: int, tmpdir: Path):
    data = stv.read_bytes()
    if len(data) < BLOCK * 2:
        return None, "too small"

    chans = [bytearray(), bytearray()]
    for i in range(0, len(data), BLOCK):
        chans[(i // BLOCK) % 2].extend(data[i:i + BLOCK])

    pcm = []
    for ci, buf in enumerate(chans):
        vag = tmpdir / ("_ch%d.vag" % ci)
        raw = tmpdir / ("_ch%d.raw" % ci)
        vag.write_bytes(buf)
        r = subprocess.run(
            ["ffmpeg", "-hide_banner", "-v", "error", "-f", "vag",
             "-i", str(vag), "-f", "s16le", str(raw), "-y"],
            capture_output=True,
        )
        if r.returncode:
            return None, "ffmpeg vag failed: " + r.stderr.decode("utf-8", "replace")[:100]
        pcm.append(raw.read_bytes())
        vag.unlink()
        raw.unlink()

    n = min(len(pcm[0]), len(pcm[1])) // 2
    if not n:
        return None, "no samples"

    # RMS по первым ~100000 сэмплам — чтобы отличить тишину от звука
    step = max(1, n // 100000)
    vals = struct.unpack("<%dh" % min(100000, n), pcm[0][:min(100000, n) * 2])
    rms = math.sqrt(sum(v * v for v in vals) / max(1, len(vals)))

    dst.parent.mkdir(parents=True, exist_ok=True)
    tmpw = dst.with_name(dst.name + ".tmp")
    with wave.open(str(tmpw), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(rate)
        frame = bytearray()
        for i in range(n):
            frame += pcm[0][i * 2:i * 2 + 2] + pcm[1][i * 2:i * 2 + 2]
            if len(frame) >= 4_000_000:
                w.writeframes(frame)
                frame = bytearray()
        if frame:
            w.writeframes(frame)
    os.replace(tmpw, dst)
    return {"samples": n, "seconds": n / float(rate), "rms": rms}, "OK"


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", type=Path, default=DEFAULT_SRC)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--rate", type=int, default=48000)
    ap.add_argument("--ids", default=None, help="через запятую: 2,3,7")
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

    print("STV файлов: %d  out=%s  режим=%s" %
          (len(files), args.out, "DRY-RUN" if args.dry_run else "ЗАПИСЬ"))
    lines = [
        "# Декодирование SOUND_ID.BIN -> WAV по ID",
        "",
        "Источник: `%s`" % args.src,
        "Параметры: PSX ADPCM VAG, 2 канала, interleave 0x800, %d Гц" % args.rate,
        "Выход: `%s`" % args.out,
        "",
        "| id | STV | WAV | размер STV | длительность | RMS |",
        "|---:|---|---|---:|---:|---:|",
    ]
    tmpdir = args.out / "_tmp"
    tmpdir.mkdir(parents=True, exist_ok=True)
    ok = 0
    for sid, p in files:
        dst = args.out / ("sfx_%04d.wav" % sid)
        if args.dry_run:
            print("  %04d -> %s" % (sid, dst.name))
            continue
        info, msg = decode_one(p, dst, args.rate, tmpdir)
        if info is None:
            print("  %04d ОШИБКА: %s" % (sid, msg))
            lines.append("| %d | %s | — | %d | — | %s |" %
                         (sid, p.name, p.stat().st_size, msg))
            continue
        ok += 1
        print("  %04d -> %s  %.2f c  RMS %.0f" %
              (sid, dst.name, info["seconds"], info["rms"]))
        lines.append("| %d | %s | %s | %.1f MB | %.2f c | %.0f |" %
                     (sid, p.name, dst.name, p.stat().st_size / 1048576,
                      info["seconds"], info["rms"]))
    try:
        tmpdir.rmdir()
    except OSError:
        pass

    if not args.dry_run:
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print("Готово: %d/%d, отчёт %s" % (ok, len(files), REPORT))
    else:
        print("Ничего не записано.")


if __name__ == "__main__":
    main()
