"""Print PS2 NORMAL record 68 as UTF-8 CSV without modifying game resources."""
import csv
import struct
import sys
from pathlib import Path


def records(data):
    if len(data) != 7944:
        raise ValueError("Unexpected NORMAL record 68 size")
    for i in range(96):
        name = data[26*i:26*i+26].split(b"\0")[0].decode("cp932")
        if not name:
            continue
        desc = data[2496+42*i:2496+42*i+42].split(b"\0")[0].decode("cp932")
        yield (i, name, desc, *(data[o+i] for o in (6792,6888,6984,7080,7176)),
               struct.unpack_from("<h",data,7272+2*i)[0],
               *(data[o+i] for o in (7464,7560,7656)))


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    source = root / "SOURCE/original_resources/NORMAL.BIN/NORMAL.BIN_00000068.BIN"
    sys.stdout.reconfigure(encoding="utf-8")
    writer = csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow("id name description target count duration mp effect value movie raw7560 raw7656".split())
    writer.writerows(records(source.read_bytes()))
