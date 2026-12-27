"""Build frame sheets from the ZNT_SHOTS directory used by qa_edge_frames."""
from pathlib import Path
from PIL import Image, ImageDraw
import sys
def sheet(src, dst, width=240, samples=8):
    groups={}
    for p in sorted(src.glob("edge_*_*.png")):
        _,scene,ms=p.stem.split("_")
        groups.setdefault(scene,[]).append((ms,p))
    if not groups:
        raise ValueError("No edge frames")
    h=width*9//16
    image=Image.new("RGB",(width*samples,len(groups)*(h+20)),"#171b25")
    draw=ImageDraw.Draw(image)
    for row,(name,files) in enumerate(groups.items()):
        for col in range(samples):
            ms,p=files[round(col*(len(files)-1)/(samples-1))]
            x,y=col*width,row*(h+20)
            with Image.open(p) as frame:
                image.paste(frame.resize((width,h),Image.Resampling.LANCZOS),(x,y))
            draw.text((x+4,y+h+2),f"{name}   {int(ms)} ms",fill="white")
    image.save(dst,quality=91)
if __name__=="__main__":
    sheet(Path(sys.argv[1]),Path(sys.argv[2]),*map(int,sys.argv[3:]))
