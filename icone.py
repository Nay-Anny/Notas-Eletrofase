from PIL import Image, ImageDraw
import base64, io, os, shutil
IMG = open("imagem1.txt").read() + open("imagem2.txt").read()
im = Image.open(io.BytesIO(base64.b64decode(IMG))).convert("RGBA")
S = 192
def mask(circle):
    m = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(m)
    if circle:
        md.ellipse([0, 0, S - 1, S - 1], fill=255)
    else:
        md.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=255)
    x = im.copy()
    x.putalpha(m)
    return x
r = "android/app/src/main/res/"
shutil.rmtree(r + "mipmap-anydpi-v26", ignore_errors=True)
for n2, s in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
    p = r + "mipmap-" + n2 + "/"
    os.makedirs(p, exist_ok=True)
    mask(False).resize((s, s), Image.LANCZOS).save(p + "ic_launcher.png")
    mask(True).resize((s, s), Image.LANCZOS).save(p + "ic_launcher_round.png")
print("icone ok")
