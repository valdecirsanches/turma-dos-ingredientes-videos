"""Gera o sprite de boca aberta alinhado ao fechado: recorta a versão editada, alinha pelo bbox,
acha a região que mudou (boca) e cola só essa região no sprite fechado.
Uso: mouth.py closed_cut.png open_raw.png out_open.png out_closed_crop.png"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
import subprocess
cc, oraw, out_o, out_c = sys.argv[1:5]
subprocess.run(["python3", "/home/claude/t3d/cutout.py", oraw, "/tmp/_o.png", "-", sys.argv[5] if len(sys.argv)>5 else "236"], check=True, capture_output=True)
C = Image.open(cc); O = Image.open("/tmp/_o.png")
bc = C.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox()
bo = O.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox()
Cc = C.crop(bc)
Oc = O.crop(bo).resize(Cc.size, Image.LANCZOS)
a = np.asarray(Cc).astype(np.float32); b = np.asarray(Oc).astype(np.float32)
diff = np.abs(a[..., :3] - b[..., :3]).mean(axis=2) * (a[..., 3] > 128) * (b[..., 3] > 128)
m = diff > 40
m = ndimage.binary_opening(m, iterations=2)
lab, n = ndimage.label(m)
H, W = m.shape
best, score = None, -1
for i in range(1, n + 1):   # boca: blob grande na metade de cima/meio do personagem
    ys, xs = np.where(lab == i)
    s = len(ys)
    if s > score: best, score = i, s
mask = (lab == best)
ys, xs = np.where(mask)
y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
pad = int(0.35 * max(y1 - y0, x1 - x0)) + 8
box = np.zeros_like(mask); box[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad] = True
M = Image.fromarray((box * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(pad * 0.35))
res = Cc.copy(); res.paste(Oc, (0, 0), M)
res.putalpha(Cc.getchannel("A"))
res.save(out_o); Cc.save(out_c)
print(out_o, "mouth box", (x0, y0, x1, y1), "size", Cc.size)
