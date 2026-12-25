"""Capa: quadro expressivo do vídeo + texto curto e grande. Uso: python3 capa.py video.mp4 segundos "TEXTO" saida.jpg"""
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
src, t, text, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", src, "-frames:v", "1", "/tmp/_f.png"], check=True)
im = Image.open("/tmp/_f.png").convert("RGB").resize((W, H), Image.LANCZOS)
# o vídeo já tem a caixa do gancho no topo; cobre com faixa sólida para a capa ficar limpa
grad = Image.new("L", (1, H))
for y in range(H):
    grad.putpixel((0, y), int(max(0, (y - H * 0.55) / (H * 0.45)) * 200))
dark = Image.new("RGB", (W, H), (0, 0, 0))
im = Image.composite(dark, im, grad.resize((W, H)))
d = ImageDraw.Draw(im)
def wrap(txt, f, maxw):
    out, cur = [], ""
    for w in txt.split():
        tt = (cur + " " + w).strip()
        if d.textlength(tt, font=f) > maxw and cur: out.append(cur); cur = w
        else: cur = tt
    return out + [cur]
size = 150
while True:
    f = ImageFont.truetype(FB, size); lines = wrap(text, f, 980)
    if len(lines) <= 2 or size <= 100: break
    size -= 10
lh = int(size * 1.12); y0 = int(H * 0.70) - lh * len(lines) // 2
for i, l in enumerate(lines):
    d.text((W / 2, y0 + i * lh), l, font=f, fill=(255, 221, 0), anchor="mt", stroke_width=14, stroke_fill=(0, 0, 0))
im.save(out, quality=92)
print(out)
