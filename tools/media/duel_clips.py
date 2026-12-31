"""Build battle playback copies, preserving the original silent 30 fps WebMs."""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[2] / "RENPY_GAME/game/video"
out = root / "battle"
out.mkdir(exist_ok=True)
for n in range(1, 16):
    source = root / f"BTLMOV{n:02}.webm"
    last = {1:162, 2:134, 3:134, 7:73, 8:73, 13:110}.get(n, 103)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(source),
                    "-vf", f"trim=start_frame=24:end_frame={last+1},setpts=PTS-STARTPTS",
                    "-c:v", "libvpx-vp9", "-crf", "14", "-b:v", "0", "-threads", "4",
                    "-deadline", "realtime", "-cpu-used", "5", str(out / source.name)], check=True)
