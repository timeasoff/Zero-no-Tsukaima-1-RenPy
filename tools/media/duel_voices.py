"""Rebuild only the numbered combat clips used by the story battle screen."""
import re
import struct
import subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parents[2]
GAME = ROOT / "RENPY_GAME/game"


def convert(number):
    source = ROOT / f"SOURCE/original_resources/VOICE_ID.BIN/VOICE_ID.BIN_{number:08X}.STV"
    target = GAME / f"audio/voices/duel_{number:05d}.ogg"
    raw = source.read_bytes()
    # STV is headerless mono PSX ADPCM. Supply a real VAG header so ffmpeg
    # does not consume the first three audio blocks as header data.
    header = struct.pack(">4sIIII28x",b"VAGp",32,0,len(raw),22050)
    encoded = subprocess.run([
        "ffmpeg","-v","error","-f","vag","-i","pipe:0","-af",
        "silenceremove=start_periods=1:start_threshold=-53dB:start_silence=0.04,"
        "areverse,silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.08,areverse",
        "-c:a","libvorbis","-q:a","5","-f","ogg","pipe:1"],
        input=header+raw,stdout=subprocess.PIPE,check=True).stdout
    if not encoded.startswith(b"OggS") or len(encoded)<4000:
        raise ValueError(source)
    target.write_bytes(encoded)


if __name__=="__main__":
    code = (GAME/"scripts/battle/duel_audio.rpy").read_text("utf8")
    numbers = sorted(set(map(int,re.findall(r"\b\w+=(\d+)\b",code.split("def duel_say")[0]))))
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(convert,numbers))
    print(len(numbers),"voice clips")
