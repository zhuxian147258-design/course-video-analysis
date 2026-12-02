import os, glob
from PIL import Image, ImageDraw, ImageFont

ROOT = r"C:\deep seek\course_work\frames"
OUT = r"C:\deep seek\course_work\sheets"
os.makedirs(OUT, exist_ok=True)
COLS, ROWS = 4, 4
TW, TH = 480, 272
font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 18)
KEEP = {"08", "09", "10", "11"}

for d in sorted(glob.glob(os.path.join(ROOT, "*"))):
    if not os.path.isdir(d) or os.path.basename(d)[:2] not in KEEP:
        continue
    files = sorted(glob.glob(os.path.join(d, "*.jpg")))
    if not files:
        continue
    n = COLS * ROWS
    step = max(1, len(files) // n)
    pick = files[::step][:n]
    sheet = Image.new("RGB", (COLS * TW, ROWS * TH), (20, 20, 20))
    dr = ImageDraw.Draw(sheet)
    for i, f in enumerate(pick):
        im = Image.open(f).convert("RGB").resize((TW, TH))
        x, y = (i % COLS) * TW, (i // COLS) * TH
        sheet.paste(im, (x, y))
        t = os.path.splitext(os.path.basename(f))[0][1:]
        lab = f"{int(t)//60:02d}:{int(t)%60:02d}"
        dr.rectangle([x, y, x + 70, y + 24], fill=(0, 0, 0))
        dr.text((x + 4, y + 3), lab, fill=(255, 230, 0), font=font)
        dr.rectangle([x, y, x + TW - 1, y + TH - 1], outline=(90, 90, 90))
    name = os.path.basename(d)
    sheet.save(os.path.join(OUT, name + ".jpg"), quality=80)
    print(name, len(pick))
