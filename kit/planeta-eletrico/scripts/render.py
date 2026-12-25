"""Planeta Elétrico — renderiza o vídeo vertical 1080x1920 a partir do episódio JSON.
Uso:
  render.py EP.json timing.json video.mp4            (vídeo sem áudio)
  render.py EP.json timing.json still SEG SEGUNDO    (PNG de conferência -> still_SEG_SEGUNDO.png)
timing.json: {"segments": [{"T": dur, "voice_start": s, "voice_dur": d}, ...]}
"""
import sys, json, math, subprocess, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
import os, glob
FONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
if not os.path.exists(FONT):
    _c = glob.glob("/usr/share/fonts/**/Montserrat*wght*.ttf", recursive=True)
    FONT = _c[0] if _c else None
_fc = {}
def F(size, weight="ExtraBold"):
    k = (size, weight)
    if k not in _fc:
        if FONT:
            f = ImageFont.truetype(FONT, size)
            try: f.set_variation_by_name(weight)
            except Exception: pass
        else:
            f = ImageFont.truetype("DejaVuSans-Bold.ttf", size)
        _fc[k] = f
    return _fc[k]

BG1, BG2 = (8, 18, 38), (14, 46, 74)
WHITE, INK, MUTED = (255, 255, 255), (8, 18, 38), (170, 190, 215)
def hexc(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def mix(c1, c2, k): return tuple(int(a + (b - a) * k) for a, b in zip(c1, c2))

# ---------- fundo estático ----------
def make_bg():
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H): d.line([(0, y), (W, y)], fill=mix(BG1, BG2, y / H))
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for x in range(0, W, 60): gd.line([(x, 0), (x, H)], fill=(255, 255, 255, 10))
    for y in range(0, H, 60): gd.line([(0, y), (W, y)], fill=(255, 255, 255, 10))
    return Image.alpha_composite(im.convert("RGBA"), g).convert("RGB")
BG = make_bg()
random.seed(7)
PARTS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(2, 5), random.uniform(10, 40)) for _ in range(40)]

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def bolt(d, cx, cy, s, fill):
    pts = [(0.15, -1), (-0.55, 0.12), (-0.05, 0.12), (-0.2, 1), (0.55, -0.15), (0.05, -0.15), (0.3, -1)]
    d.polygon([(cx + x * s, cy + y * s) for x, y in pts], fill=fill)

# ---------- ilustrações (área: y 640..1240, centro 540,940) ----------
CX, CY = 540, 940

def ill_intro(d, t, T, seg, col):
    p = 1 + 0.06 * math.sin(t * 5)
    for r, a in ((260, 30), (200, 60), (150, 110)):
        rr = r * p; d.ellipse([CX - rr, CY - 60 - rr, CX + rr, CY - 60 + rr], outline=col + (a,), width=6)
    bolt(d, CX, CY - 60, 120 * p, col + (255,))
    for i, tz in enumerate(seg["teasers"]):
        k = back((t - 0.6 - i * 0.9) / 0.5)
        if k <= 0: continue
        y = CY + 170 + i * 0 ; x0 = 90 + i * 310
        f = F(30, "Bold"); tw = d.textlength(tz, font=f)
        bw = 290; bx = x0; by = CY + 230 - 30 * (1 - k)
        d.rounded_rectangle([bx, by, bx + bw, by + 90], 22, fill=(255, 255, 255, int(235 * clamp(k))))
        ls = wrap(d, tz, F(28, "Bold"), bw - 30)
        for j, l in enumerate(ls):
            lw = d.textlength(l, font=F(28, "Bold"))
            d.text((bx + bw / 2 - lw / 2, by + 45 - len(ls) * 17 + j * 34), l, font=F(28, "Bold"), fill=INK)

def car_shape(d, x, y, s, body, t):
    # carro compacto de lado; (x,y)=centro das rodas no chão
    b = [(-1.6, -0.35), (-1.55, -0.75), (-1.0, -0.85), (-0.55, -1.35), (0.55, -1.38), (1.1, -0.9), (1.6, -0.75), (1.65, -0.35)]
    d.polygon([(x + px * s, y + py * s) for px, py in b], fill=body)
    win = [(-0.45, -0.9), (-0.42, -1.25), (0.0, -1.27), (0.0, -0.9)]
    win2 = [(0.1, -0.9), (0.1, -1.27), (0.5, -1.26), (0.9, -0.9)]
    for wp in (win, win2): d.polygon([(x + px * s, y + py * s) for px, py in wp], fill=(190, 230, 255, 255))
    for wx in (-0.95, 1.0):
        r = 0.36 * s; d.ellipse([x + wx * s - r, y - 0.35 * s - r, x + wx * s + r, y - 0.35 * s + r], fill=(30, 30, 40, 255))
        r2 = 0.17 * s; d.ellipse([x + wx * s - r2, y - 0.35 * s - r2, x + wx * s + r2, y - 0.35 * s + r2], fill=(200, 200, 210, 255))
        a = t * 12
        d.line([(x + wx * s + math.cos(a) * r2, y - 0.35 * s + math.sin(a) * r2), (x + wx * s - math.cos(a) * r2, y - 0.35 * s - math.sin(a) * r2)], fill=(60, 60, 70, 255), width=4)
    d.ellipse([x + 1.45 * s, y - 0.7 * s, x + 1.62 * s, y - 0.55 * s], fill=(255, 240, 160, 255))
    bolt(d, x + 0.05 * s, y - 0.6 * s, 0.17 * s, (255, 255, 255, 255))

def ill_car(d, t, T, seg, col):
    d.line([(60, CY + 170), (1020, CY + 170)], fill=(255, 255, 255, 60), width=4)
    for i in range(12):
        xx = (i * 110 - t * 260) % 1100 - 40
        d.line([(xx, CY + 200), (xx + 50, CY + 200)], fill=(255, 255, 255, 40), width=6)
    k = ease(t / 1.4); x = -300 + (CX + 300) * k
    car_shape(d, x, CY + 170, 150, col + (255,), t)
    # mapa do Ceará estilizado: pino
    k2 = back((t - 1.5) / 0.5)
    if k2 > 0:
        px, py = 860, CY - 210
        d.ellipse([px - 46 * k2, py - 46 * k2, px + 46 * k2, py + 46 * k2], fill=(255, 90, 95, 255))
        d.polygon([(px - 30 * k2, py + 25 * k2), (px + 30 * k2, py + 25 * k2), (px, py + 90 * k2)], fill=(255, 90, 95, 255))
        d.ellipse([px - 16 * k2, py - 16 * k2, px + 16 * k2, py + 16 * k2], fill=WHITE + (255,))
        f = F(34, "Bold"); s = seg.get("pin", "Horizonte (CE)"); d.text((px - d.textlength(s, font=f) / 2, py + 100), s, font=f, fill=WHITE)

def ill_bars(d, t, T, seg, col):
    bars = seg["bars"]; mx = max(v for _, v in bars)
    for i, (name, v) in enumerate(bars):
        y = CY - 220 + i * 150; k = ease((t - 0.3 - i * 0.35) / 1.0)
        d.text((90, y - 52), (f"{i + 1}º  " if seg.get("rank", True) else "") + name, font=F(36, "Bold"), fill=WHITE)
        d.rounded_rectangle([90, y, 90 + 760, y + 70], 18, fill=(255, 255, 255, 30))
        wv = 760 * v / mx * k
        if wv > 36: d.rounded_rectangle([90, y, 90 + wv, y + 70], 18, fill=(col if i == 0 else mix(col, (120, 140, 160), 0.5)) + (255,))
        num = f"{int(v * k):,}".replace(",", "."); f = F(38)
        d.text((90 + max(wv, 36) + 16, y + 12), num, font=f, fill=WHITE)

def ill_battery(d, t, T, seg, col):
    bx0, by0, bx1, by1 = 230, CY - 230, 790, CY + 190
    d.rounded_rectangle([bx0, by0, bx1, by1], 40, outline=WHITE + (255,), width=14)
    d.rounded_rectangle([bx1 + 8, CY - 80, bx1 + 60, CY + 40], 12, fill=WHITE + (255,))
    k = ease((t - 0.3) / 2.2) * seg["fill"]
    iw = (bx1 - bx0 - 48) * k
    if iw > 10:
        d.rounded_rectangle([bx0 + 24, by0 + 24, bx0 + 24 + iw, by1 - 24], 24, fill=col + (255,))
    # átomos de enxofre (S) flutuando
    for i in range(7):
        ax = bx0 + 70 + i * 72; ay = CY - 20 + math.sin(t * 2.5 + i) * 90
        r = 26; inside = ax < bx0 + 24 + iw
        d.ellipse([ax - r, ay - r, ax + r, ay + r], fill=(INK if inside else col) + (255,))
        f = F(28); d.text((ax - d.textlength("S", font=f) / 2, ay - 18), "S", font=f, fill=(col if inside else INK))
    pct = seg.get("fill_label") or f"{int(k * 100)}%"; f = F(44)
    d.text((CX - d.textlength(pct, font=f) / 2, by1 + 30), pct, font=f, fill=WHITE)

def sun(d, x, y, r, t, col=(255, 210, 63)):
    for i in range(12):
        a = i * math.pi / 6 + t * 0.6
        d.line([(x + math.cos(a) * r * 1.25, y + math.sin(a) * r * 1.25), (x + math.cos(a) * r * 1.6, y + math.sin(a) * r * 1.6)], fill=col + (255,), width=10)
    d.ellipse([x - r, y - r, x + r, y + r], fill=col + (255,))

def panel(d, x, y, w, h, alpha=255):
    sk = 0.35 * h
    poly = [(x + sk, y), (x + w + sk, y), (x + w, y + h), (x, y + h)]
    d.polygon(poly, fill=(30, 80, 160, alpha), outline=(200, 220, 255, alpha))
    for i in range(1, 4):
        fx = i / 4; d.line([(x + sk + w * fx, y), (x + w * fx, y + h)], fill=(200, 220, 255, alpha), width=2)
    for j in range(1, 3):
        fy = j / 3; d.line([(x + sk * (1 - fy), y + h * fy), (x + w + sk * (1 - fy), y + h * fy)], fill=(200, 220, 255, alpha), width=2)

def ill_solar(d, t, T, seg, col):
    sun(d, 860, CY - 230, 60, t)
    for i in range(3):
        panel(d, 70 + i * 150, CY - 250 + i * 0, 140, 90)
    # comparação de barras verticais
    cmp_ = seg["compare"]; mx = max(v for _, v, _ in cmp_)
    for i, (lab, v, u) in enumerate(cmp_):
        k = ease((t - 0.5 - i * 0.6) / 1.0); x = 250 + i * 330; base = CY + 230; hh = 300 * v / mx * k
        c = col if i == 0 else mix(col, (255, 90, 95), 0.6)
        if hh > 4: d.rounded_rectangle([x, base - hh, x + 200, base], 16, fill=c + (255,))
        f = F(40); s = f"{v:.1f} {u}".replace(".", ","); d.text((x + 100 - d.textlength(s, font=f) / 2, base - hh - 56), s, font=f, fill=WHITE)
        f2 = F(36, "Bold"); d.text((x + 100 - d.textlength(lab, font=f2) / 2, base + 14), lab, font=f2, fill=MUTED)
    k3 = back((t - 2.2) / 0.5)
    if k3 > 0:
        ax0, ax1, ay = 470, 560, CY + 60
        d.line([(ax0, ay), (ax1, ay)], fill=WHITE + (255,), width=8)
        d.polygon([(ax1, ay - 18), (ax1 + 26, ay), (ax1, ay + 18)], fill=WHITE + (255,))

def ill_geo(d, t, T, seg, col):
    top = CY - 170
    layers = [((70, 140, 70), 30), ((120, 85, 55), 90), ((95, 70, 60), 90), ((160, 60, 40), 90), ((230, 110, 30), 90)]
    y = top
    for c, h in layers:
        d.rectangle([60, y, 1020, y + h], fill=c + (255,)); y += h
    glow = 0.5 + 0.5 * math.sin(t * 4)
    d.rectangle([60, y - 90, 1020, y], fill=mix((230, 110, 30), (255, 200, 80), glow) + (255,))
    # torre e laser
    tx = CX; d.polygon([(tx - 60, top), (tx + 60, top), (tx + 20, top - 100), (tx - 20, top - 100)], fill=(210, 220, 235, 255))
    k = ease((t - 0.4) / 2.5); ly = top + (y - top - 20) * k
    for wdt, a in ((40, 60), (22, 140), (8, 255)):
        d.line([(tx, top), (tx, ly)], fill=(255, 70, 90, a), width=wdt)
    if k > 0.02:
        for i in range(8):
            a = t * 9 + i; r = 18 + 12 * math.sin(t * 13 + i)
            d.ellipse([tx + math.cos(a) * 30 - 6, ly + math.sin(a) * 18 - 6, tx + math.cos(a) * 30 + 6, ly + math.sin(a) * 18 + 6], fill=(255, 220, 120, 255))
    f = F(30, "Bold"); s = "calor profundo, 24h por dia"
    if k > 0.95: d.text((CX - d.textlength(s, font=f) / 2, y + 14), s, font=f, fill=WHITE)

def ill_island(d, t, T, seg, col):
    sun(d, 820, CY - 230, 55, t)
    # mar
    for i in range(6):
        yy = CY + 90 + i * 30; pts = []
        for x in range(40, 1041, 20): pts.append((x, yy + 8 * math.sin(x / 50 + t * 2 + i)))
        d.line(pts, fill=(46, 196, 241, 220 - i * 25), width=6)
    # ilha com morro (silhueta genérica)
    d.polygon([(140, CY + 95), (250, CY - 20), (330, CY - 60), (390, CY - 230), (430, CY - 250), (470, CY - 120), (600, CY - 50), (780, CY + 20), (900, CY + 95)], fill=(60, 150, 90, 255))
    d.polygon([(390, CY - 230), (430, CY - 250), (452, CY - 170), (405, CY - 160)], fill=(90, 110, 100, 255))
    # painéis solares na ilha
    for i in range(4):
        k = back((t - 0.6 - i * 0.25) / 0.4)
        if k > 0: panel(d, 520 + i * 75, CY - 40 + i * 12 - 20 * (1 - k), 62, 34)
    # coqueiro
    d.line([(250, CY - 20), (230, CY - 140)], fill=(120, 80, 40, 255), width=12)
    for a in (-2.6, -2.0, -1.2, -0.5):
        d.line([(230, CY - 140), (230 + math.cos(a) * 80, CY - 140 + math.sin(a) * 40 + 30)], fill=(40, 160, 80, 255), width=14)
    # carrinho elétrico passando
    x = 160 + ((t * 120) % 600)
    car_shape(d, x, CY + 40, 30, (255, 255, 255, 255), t)

def ill_outro(d, t, T, seg, col):
    p = 1 + 0.05 * math.sin(t * 5)
    bolt(d, CX, CY - 120, 110 * p, col + (255,))
    k = back((t - 0.4) / 0.5)
    if k > 0:
        bw, bh = 560 * k, 120 * k
        d.rounded_rectangle([CX - bw / 2, CY + 80 - bh / 2, CX + bw / 2, CY + 80 + bh / 2], 60, fill=(255, 60, 70, 255))
        if k > 0.8:
            f = F(52); s = "SEGUE O CANAL"; d.text((CX - d.textlength(s, font=f) / 2, CY + 50), s, font=f, fill=WHITE)
    k2 = back((t - 1.2) / 0.5)
    if k2 > 0:
        f = F(36, "Bold"); s = "💬 Comenta aí!".replace("💬 ", ""); d.text((CX - d.textlength(s, font=f) / 2, CY + 190), s, font=f, fill=WHITE)

def turbine(d, x, y, h, t, speed=2.0, col=(240, 245, 250)):
    d.polygon([(x - h * 0.03, y), (x + h * 0.03, y), (x + h * 0.012, y - h), (x - h * 0.012, y - h)], fill=col + (255,))
    for i in range(3):
        a = t * speed + i * 2 * math.pi / 3; L = h * 0.48
        tip = (x + math.cos(a) * L, y - h + math.sin(a) * L)
        side = (x + math.cos(a + 0.12) * L * 0.25, y - h + math.sin(a + 0.12) * L * 0.25)
        d.polygon([(x, y - h), side, tip], fill=col + (255,))
    d.ellipse([x - h * 0.03, y - h - h * 0.03, x + h * 0.03, y - h + h * 0.03], fill=(180, 190, 200, 255))

def ill_clock(d, t, T, seg, col):
    cx, cy, R = CX, CY - 10, 230
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(255, 255, 255, 25), outline=WHITE + (255,), width=10)
    # faixas: dia (sol) e ponta (fim de tarde) — arco de 24h, 0h no topo
    def ang(hh): return math.radians(hh / 24 * 360 - 90)
    def arc(h0, h1, c, w):
        pts = [(cx + math.cos(ang(h)) * (R - 40), cy + math.sin(ang(h)) * (R - 40)) for h in [h0 + (h1 - h0) * i / 30 for i in range(31)]]
        d.line(pts, fill=c + (255,), width=w)
    k = ease((t - 0.3) / 1.5)
    if k > 0: arc(6, 6 + 12 * k, (255, 210, 63), 34)
    k2 = ease((t - 1.6) / 0.8)
    if k2 > 0: arc(18, 18 + 3 * k2, (255, 90, 95), 34)
    for hh in range(24):
        a = ang(hh); r1 = R - 12; r2 = R - (22 if hh % 6 else 34)
        d.line([(cx + math.cos(a) * r1, cy + math.sin(a) * r1), (cx + math.cos(a) * r2, cy + math.sin(a) * r2)], fill=WHITE + (255,), width=4)
    hh = (t * 2.2) % 24; a = ang(hh)
    d.line([(cx, cy), (cx + math.cos(a) * (R - 80), cy + math.sin(a) * (R - 80))], fill=WHITE + (255,), width=10)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=WHITE + (255,))
    f = F(30, "Bold")
    for lab, h, c in (("SOL", 12, (255, 210, 63)), ("PONTA", 19.5, (255, 90, 95))):
        if (lab == "SOL" and k > 0.9) or (lab == "PONTA" and k2 > 0.9):
            a = ang(h); x = cx + math.cos(a) * (R + 70); y = cy + math.sin(a) * (R + 50)
            d.text((x - d.textlength(lab, font=f) / 2, y - 18), lab, font=f, fill=c)

def ill_wind(d, t, T, seg, col):
    hor = CY + 120
    d.rectangle([60, hor, 1020, CY + 300], fill=(20, 70, 120, 255))
    for i in range(5):
        yy = hor + 20 + i * 34; pts = [(x, yy + 6 * math.sin(x / 45 + t * 2 + i)) for x in range(60, 1021, 20)]
        d.line(pts, fill=(123, 223, 242, 160 - i * 25), width=5)
    for i, (x, h) in enumerate(((220, 300), (470, 380), (720, 330), (900, 250))):
        k = back((t - 0.2 - i * 0.25) / 0.5)
        if k > 0: turbine(d, x, hor, h * min(1.0, k), t, 2.4 + i * 0.3)
    for i in range(6):  # linhas de vento
        x = (t * 300 + i * 190) % 1100 - 60; y = CY - 280 + i * 40
        d.line([(x, y), (x + 120, y)], fill=(255, 255, 255, 90), width=5)

def ill_kite(d, t, T, seg, col):
    sun(d, 870, CY - 260, 50, t)
    d.polygon([(60, CY + 140), (1020, CY + 110), (1020, CY + 300), (60, CY + 300)], fill=(240, 215, 160, 255))  # praia
    for i in range(4):
        yy = CY + 40 + i * 26; pts = [(x, yy + 7 * math.sin(x / 50 + t * 2 + i)) for x in range(60, 1021, 20)]
        d.line(pts, fill=(46, 196, 241, 220 - i * 40), width=6)
    for i, x in enumerate((140, 260, 380)):
        turbine(d, x, CY + 130, 200 - i * 30, t, 2.2)
    # kitesurfistas
    for i, (bx, by, c) in enumerate(((620, CY + 60, (255, 90, 95)), (820, CY + 80, (255, 210, 63)))):
        x = bx + 40 * math.sin(t * 0.8 + i * 2); y = by
        kx = x + 60 + 20 * math.sin(t * 1.3 + i); ky = CY - 230 + 30 * math.sin(t * 1.1 + i)
        d.line([(x, y - 40), (kx - 60, ky + 20)], fill=(255, 255, 255, 180), width=2)
        d.line([(x, y - 40), (kx + 60, ky + 20)], fill=(255, 255, 255, 180), width=2)
        d.chord([kx - 90, ky - 40, kx + 90, ky + 80], 180, 360, fill=c + (255,))
        d.line([(x - 30, y), (x + 30, y)], fill=WHITE + (255,), width=8)  # prancha
        d.ellipse([x - 10, y - 75, x + 10, y - 55], fill=(60, 40, 30, 255))
        d.line([(x, y - 55), (x, y - 15)], fill=(60, 40, 30, 255), width=8)

ILL = dict(intro=ill_intro, car=ill_car, bars=ill_bars, battery=ill_battery, solar=ill_solar, geo=ill_geo, island=ill_island, outro=ill_outro, clock=ill_clock, wind=ill_wind, kite=ill_kite)

# ---------- legenda: blocos de ~5 palavras, tempo proporcional às letras ----------
def caption_chunks(text, n=5):
    w = text.split(); out = []
    i = 0
    while i < len(w):
        ch = w[i:i + n]; i += n
        out.append(" ".join(ch))
    return out

def frame(ep, tim, si, t, total_t, seg_starts):
    seg = ep["segments"][si]; st = tim["segments"][si]; T = st["T"]; col = hexc(seg["color"])
    im = BG.copy(); d = ImageDraw.Draw(im, "RGBA")
    for (px, py, r, sp) in PARTS:
        yy = (py - total_t * sp) % H; d.ellipse([px - r, yy - r, px + r, yy + r], fill=col + (50,))
    # topo: marca + data
    bolt(d, 98, 112, 34, (255, 210, 63, 255))
    d.text((140, 82), "PLANETA ELÉTRICO", font=F(44), fill=WHITE)
    f = F(32, "SemiBold"); d.text((1000 - d.textlength(ep["date"], font=f), 92), ep["date"], font=f, fill=MUTED)
    # barra de progresso por segmento
    n = len(ep["segments"]); gap = 10; bw = (920 - gap * (n - 1)) / n
    for i in range(n):
        x = 80 + i * (bw + gap); d.rounded_rectangle([x, 170, x + bw, 180], 5, fill=(255, 255, 255, 50))
        k = 1 if i < si else (clamp(t / T) if i == si else 0)
        if k > 0: d.rounded_rectangle([x, 170, x + max(10, bw * k), 180], 5, fill=WHITE + (255,))
    # chip
    ki = ease(t / 0.35)
    f = F(34); cw = d.textlength(seg["chip"], font=f) + 56; cx0 = 80 - 40 * (1 - ki)
    d.rounded_rectangle([cx0, 230, cx0 + cw, 296], 33, fill=col + (int(255 * ki),))
    d.text((cx0 + 28, 242), seg["chip"], font=f, fill=INK + (int(255 * ki),))
    if seg.get("source"):
        fs = F(26, "Medium"); d.text((cx0 + cw + 20, 250), seg["source"], font=fs, fill=MUTED + (int(255 * ki),))
    # manchete
    fh = F(74); lines = wrap(d, seg["headline"], fh, 920)
    if len(lines) > 3: fh = F(62); lines = wrap(d, seg["headline"], fh, 920)
    for j, l in enumerate(lines):
        k = ease((t - 0.1 - j * 0.12) / 0.45); y = 340 + j * (fh.size + 12) + 30 * (1 - k)
        d.text((80, y), l, font=fh, fill=WHITE + (int(255 * k),))
    # ilustração
    ILL[seg["kind"]](d, t, T, seg, col)
    # número grande
    if seg.get("stat"):
        k = back((t - 0.8) / 0.5)
        if k > 0:
            fs = F(max(24, int(120 * min(1.0, k)))); s = seg["stat"]
            d.text((80, 1250), s, font=fs, fill=col + (255,))
            fl = F(34, "SemiBold"); d.text((84, 1395), seg["stat_label"], font=fl, fill=WHITE + (int(230 * clamp(k)),))
    # legenda
    chunks = caption_chunks(seg["text"]); vs, vd = st["voice_start"], st["voice_dur"]
    tot = sum(len(c) + 4 for c in chunks); acc = 0; cur = None
    for c in chunks:
        a = vs + vd * acc / tot; acc += len(c) + 4; b = vs + vd * acc / tot
        if a <= t < b: cur = c
    if cur is None and t >= vs + vd: cur = None
    if cur:
        fc = F(50); ls = wrap(d, cur, fc, 820); hh = len(ls) * 64 + 40; y0 = 1490
        mw = max(d.textlength(l, font=fc) for l in ls)
        d.rounded_rectangle([CX - mw / 2 - 30, y0, CX + mw / 2 + 30, y0 + hh], 24, fill=(0, 0, 0, 150))
        for j, l in enumerate(ls):
            lw = d.textlength(l, font=fc)
            d.text((CX - lw / 2, y0 + 20 + j * 64), l, font=fc, fill=(255, 230, 90) if j == 0 else WHITE, stroke_width=0)
    return im

def main():
    ep = json.load(open(sys.argv[1], encoding="utf-8")); tim = json.load(open(sys.argv[2]))
    segT = [s["T"] for s in tim["segments"]]; starts = [sum(segT[:i]) for i in range(len(segT))]
    if sys.argv[3] == "still":
        si, ts = int(sys.argv[4]), float(sys.argv[5])
        frame(ep, tim, si, ts, starts[si] + ts, starts).save(f"still_{si}_{ts}.png"); return
    total = sum(segT); nfr = int(round(total * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", sys.argv[3]], stdin=subprocess.PIPE)
    for fi in range(nfr):
        tt = fi / FPS; si = max(i for i in range(len(starts)) if starts[i] <= tt + 1e-9)
        p.stdin.write(frame(ep, tim, si, tt - starts[si], tt, starts).tobytes())
        if fi % 300 == 0: print(f"{fi}/{nfr}", flush=True)
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    main()
