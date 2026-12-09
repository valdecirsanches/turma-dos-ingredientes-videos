"""Recorta personagem/prop de fundo branco: flood-fill a partir das bordas nos pixels quase brancos.
Uso: cutout.py in.png out.png [box x0,y0,x1,y1] [thr]"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
if len(sys.argv) > 3 and sys.argv[3] != "-":
    im = im.crop(tuple(int(v) for v in sys.argv[3].split(",")))
thr = int(sys.argv[4]) if len(sys.argv) > 4 else 236
a = np.asarray(im).astype(np.int16)
near = (a.min(axis=2) >= thr) & ((a.max(axis=2) - a.min(axis=2)) < 18)
lab, n = ndimage.label(near)
border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
bg = np.isin(lab, list(border))
bg = ndimage.binary_opening(bg, iterations=1)
alpha = (~bg).astype(np.uint8) * 255
# keep only the biggest blobs (drop specks)
lab2, n2 = ndimage.label(alpha > 0)
if n2 > 1:
    sizes = ndimage.sum(alpha > 0, lab2, range(1, n2 + 1))
    keep = [i + 1 for i, s in enumerate(sizes) if s > sizes.max() * 0.02]
    alpha = np.isin(lab2, keep).astype(np.uint8) * 255
A = Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
rgba = im.copy(); rgba.putalpha(A)
bb = A.point(lambda v: 255 if v > 10 else 0).getbbox()
rgba.save(out)
print(out, bb)
