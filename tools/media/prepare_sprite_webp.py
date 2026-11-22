#!/usr/bin/env python3
"""
Готовит исходное изображение (PNG/WEBP/...) к размеру, который реально
используется движком, и ужимает в WebP без видимой потери качества.

Это тот же пайплайн, которым были обработаны спрайты и CG ремастера
(2026-11-23): Lanczos -> WebP quality=95, method=6, alpha сохраняется.

Целевые размеры определяются по исходному разрешению:

    2201 x 1920  -> 1541 x 1344   обычный спрайт (zoom 0.55 -> 0.7857143)
    2208 x 1920  -> 1546 x 1344   то же, вариант manual
    3360 x 2336  -> 2352 x 1635   tall: mage / soldier 1 / knight 1-2
    2560 x 1792  -> 1920 x 1344   CG и sky-фоны, вызываемые как type="cg"

Использование:

    python tools/media/prepare_sprite_webp.py <путь> [опции]

    <путь>           файл или папка (сканируется рекурсивно)

    --out DIR        куда писать .webp (по умолчанию — в подпапку webp_copy)
    --inplace        писать рядом с исходником вместо подпапки webp_copy
    --size WxH       явно задать целевой размер вместо авто-определения
    --quality N      качество WebP (по умолчанию 95)
    --method N       метод WebP 0..6 (по умолчанию 6, максимум сжатия)
    --apply          реально записать файлы (по умолчанию только dry-run)

Примеры:

    # по умолчанию результат попадёт в ./webp_copy/
    python tools/media/prepare_sprite_webp.py "s 7 angry.png" --apply

    # записать прямо рядом с PNG / в нужную папку
    python tools/media/prepare_sprite_webp.py "s 7 angry.png" --apply --inplace
    python tools/media/prepare_sprite_webp.py D:\\art\\sprites --out D:\\game\\images\\chara\\grok --apply
    python tools/media/prepare_sprite_webp.py foo.png --size 1541x1344 --apply

Зависимости: Pillow (добавлен в .devcontainer/Dockerfile).
"""

import argparse
import os
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Нужен Pillow: pip install Pillow (в контейнере он уже в Dockerfile)")


SUPPORTED = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff", ".tif"}

# Как и в png_to_webp.py: по умолчанию результат уходит в подпапку, а не поверх исходника
DEFAULT_OUTPUT_FOLDER = "webp_copy"

# исходный размер -> целевой размер (source * 0.70 для спрайтов, * 0.75 для CG)
TARGETS = {
    (2201, 1920): (1541, 1344),
    (2208, 1920): (1546, 1344),
    (3360, 2336): (2352, 1635),
    (2560, 1792): (1920, 1344),
}


def collect(path: Path):
    if path.is_file():
        return [path]
    if path.is_dir():
        return sorted(
            p for p in path.rglob("*")
            if p.is_file() and p.suffix.lower() in SUPPORTED
        )
    sys.exit(f"Путь не найден: {path}")


def decide_target(size, explicit):
    if explicit:
        return explicit
    return TARGETS.get(size)


def convert(src: Path, dst: Path, target, quality: int, method: int, apply: bool):
    with Image.open(src) as im:
        w, h = im.size
        mode = "RGBA" if "A" in im.getbands() else "RGB"
        out = im.convert(mode).resize(target, Image.LANCZOS)

    old = src.stat().st_size
    print(f"  {src.name}: {w}x{h} -> {target[0]}x{target[1]}  "
          f"{old/1048576:.1f} MB -> ?", end="")

    if not apply:
        print("  [dry-run]")
        return

    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(dst.name + ".rsz.tmp")
    out.save(tmp, "WEBP", quality=quality, method=method)
    os.replace(tmp, dst)
    new = dst.stat().st_size
    ratio = (1 - new / old) * 100 if old else 0
    print(f" -> {new/1048576:.1f} MB ({ratio:+.0f}%)  {dst}")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path", type=Path, help="файл или папка с изображениями")
    ap.add_argument("--out", type=Path, default=None, help="папка назначения")
    ap.add_argument("--inplace", action="store_true",
                    help="писать рядом с исходником вместо подпапки webp_copy")
    ap.add_argument("--size", default=None, help="целевой размер WxH (вместо авто)")
    ap.add_argument("--quality", type=int, default=95)
    ap.add_argument("--method", type=int, default=6)
    ap.add_argument("--apply", action="store_true", help="записать файлы")
    args = ap.parse_args()

    explicit = None
    if args.size:
        try:
            w, h = args.size.lower().replace("*", "x").split("x")
            explicit = (int(w), int(h))
        except ValueError:
            sys.exit("--size должен быть вида 1541x1344")

    files = collect(args.path)
    if not files:
        sys.exit("Изображений не найдено")

    print(f"Файлов: {len(files)}   режим: {'APPLY' if args.apply else 'DRY-RUN'}")
    print("-" * 70)

    ok = skipped = 0
    for src in files:
        with Image.open(src) as im:
            size = im.size
        target = decide_target(size, explicit)
        if target is None:
            print(f"  {src.name}: {size[0]}x{size[1]} — нет правила, пропуск "
                  f"(задайте --size)")
            skipped += 1
            continue
        if args.out:
            dst = args.out / (src.stem + ".webp")
        elif args.inplace:
            dst = src.with_suffix(".webp")
        else:
            dst = src.parent / DEFAULT_OUTPUT_FOLDER / (src.stem + ".webp")
        if dst.resolve() == src.resolve():
            print(f"  {src.name}: выход совпадает с исходником — укажите --out")
            skipped += 1
            continue
        convert(src, dst, target, args.quality, args.method, args.apply)
        ok += 1

    print("-" * 70)
    print(f"Готово: {ok} обработано, {skipped} пропущено"
          + ("" if args.apply else "  (ничего не записано, добавьте --apply)"))


if __name__ == "__main__":
    main()
