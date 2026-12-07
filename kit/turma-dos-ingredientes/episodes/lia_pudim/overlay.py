"""Overlays da amostra Chef Lia (pudim): legendas palavra-a-palavra, contadores,
toques fofos e cartão final. Escreve RGBA bruto no stdout (1080x1920, 30fps)."""
import cairo, json, math, sys, random, re

W, H, FPS = 1080, 1920, 30
TOTAL = 62.75
FONT = "Poppins"
PINK = (1.0, 0.42, 0.62)
YEL = (1.0, 0.88, 0.30)

words = json.load(open('/home/claude/ep3/words.json'))['words']
words = [w for w in words if w.get('type') == 'word']

# ---- agrupa palavras em blocos de legenda
chunks, cur = [], []
for i, w in enumerate(words):
    if cur and (len(cur) >= 3 or w['start'] - cur[-1]['end'] > 0.45 or re.search(r'[.,!?:]$', cur[-1]['text'])):
        chunks.append(cur); cur = []
    cur.append(w)
chunks.append(cur)
CH = []
for i, c in enumerate(chunks):
    s = c[0]['start'] - 0.05
    nxt = chunks[i + 1][0]['start'] - 0.05 if i + 1 < len(chunks) else 99
    e = min(nxt, c[-1]['end'] + 0.6)
    CH.append((s, e, c))

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def pop(t, t0, d=0.25):
    if t < t0: return 0
    x = (t - t0) / d
    if x >= 1: return 1
    return math.sin(x * math.pi * 0.5) * (1 + 0.25 * math.sin(x * math.pi))

def font(ctx, size, bold=True):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()

def otext(ctx, txt, x, y, size, fill=(1, 1, 1), stroke=(0, 0, 0), sw=None, center=True, alpha=1):
    font(ctx, size)
    ext = ctx.text_extents(txt)
    px = x - (ext.width / 2 + ext.x_bearing) if center else x
    ctx.move_to(px, y); ctx.text_path(txt)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(*stroke, alpha); ctx.set_line_width(sw or size * 0.16); ctx.stroke_preserve()
    ctx.set_source_rgba(*fill, alpha); ctx.fill()
    return ext

def heart(ctx, x, y, s, col=PINK, a=1):
    if s <= 0.5 or a <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0.35)
    ctx.curve_to(-1.1, -0.35, -0.55, -1.15, 0, -0.55)
    ctx.curve_to(0.55, -1.15, 1.1, -0.35, 0, 0.35)
    ctx.close_path(); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, a * 0.9); ctx.set_line_width(4); ctx.stroke_preserve()
    ctx.set_source_rgba(*col, a); ctx.fill()

def sparkle(ctx, x, y, r, a=1, col=(1, 1, 1)):
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, -r)
    for k in range(4):
        ang = k * math.pi / 2
        ctx.line_to(math.cos(ang - math.pi / 4 - math.pi / 2) * r * 0.22, math.sin(ang - math.pi / 4 - math.pi / 2) * r * 0.22)
        ctx.line_to(math.cos(ang) * r if k else 0, math.sin(ang) * r if k else -r)
    ctx.close_path(); ctx.restore()
    # estrela de 4 pontas simples
    ctx.new_path(); ctx.save(); ctx.translate(x, y)
    pts = []
    for k in range(8):
        ang = -math.pi / 2 + k * math.pi / 4
        rr = r if k % 2 == 0 else r * 0.24
        pts.append((math.cos(ang) * rr, math.sin(ang) * rr))
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path(); ctx.restore()
    ctx.set_source_rgba(*col, a); ctx.fill()

def pill(ctx, x, y, txt, size, bg, fg=(1, 1, 1), s=1, center=True, alpha=1):
    if s <= 0.01: return
    font(ctx, size)
    e = ctx.text_extents(txt)
    w, h = e.x_advance + size * 1.1, size * 1.55
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ox = -w / 2 if center else 0
    rrect(ctx, ox + 4, -h / 2 + 7, w, h, h / 2); ctx.set_source_rgba(0, 0, 0, 0.22 * alpha); ctx.fill()
    rrect(ctx, ox, -h / 2, w, h, h / 2); ctx.set_source_rgba(*bg, alpha); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, alpha); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(ox + size * 0.55, size * 0.36); ctx.set_source_rgba(*fg, alpha); ctx.show_text(txt)
    ctx.restore()
    return w

def egg_face(ctx, x, y, s, t, sweat=True):
    if s < 0.02: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rotate(math.sin(t * 9) * 0.08)
    ctx.save(); ctx.scale(1, 1.25); ctx.arc(0, 0, 60, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(1, 0.97, 0.9); ctx.fill_preserve(); ctx.set_source_rgb(0.35, 0.25, 0.2); ctx.set_line_width(5); ctx.stroke()
    for ex in (-20, 20):  # olhos arregalados
        ctx.arc(ex, -12, 14, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(0.2, 0.15, 0.1); ctx.set_line_width(3); ctx.stroke()
        ctx.arc(ex + math.sin(t * 6) * 3, -10, 6, 0, 2 * math.pi); ctx.fill()
    ctx.arc(0, 22, 11, 0, 2 * math.pi); ctx.set_source_rgb(0.55, 0.2, 0.2); ctx.fill()  # boca "o"
    for cx in (-38, 38):
        ctx.arc(cx, 12, 10, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.5, 0.6, 0.6); ctx.fill()
    if sweat:
        dy = (t * 60) % 40
        ctx.move_to(58, -50 + dy); ctx.curve_to(70, -30 + dy, 50, -30 + dy, 58, -50 + dy)
        ctx.set_source_rgba(0.5, 0.8, 1, 0.9); ctx.fill()
    ctx.restore()

def starburst(ctx, x, y, r, s, col, rot):
    if s < 0.02: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    n = 14
    for k in range(2 * n):
        ang = k * math.pi / n; rr = r if k % 2 == 0 else r * 0.78
        (ctx.move_to if k == 0 else ctx.line_to)(math.cos(ang) * rr, math.sin(ang) * rr)
    ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(6); ctx.stroke(); ctx.restore()

def clock(ctx, x, y, r, t, a):
    if r < 2: return
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
    ctx.set_source_rgba(*PINK, a); ctx.set_line_width(9); ctx.stroke()
    ang = t * 6
    ctx.set_source_rgba(0.3, 0.2, 0.25, a); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0); ctx.line_to(math.sin(ang) * r * 0.75, -math.cos(ang) * r * 0.75); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(math.sin(ang / 12) * r * 0.5, -math.cos(ang / 12) * r * 0.5); ctx.stroke()
    ctx.restore()

def snow(ctx, x, y, r, a):
    ctx.save(); ctx.translate(x, y); ctx.set_source_rgba(0.85, 0.95, 1, a); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3):
        ctx.rotate(math.pi / 3); ctx.move_to(-r, 0); ctx.line_to(r, 0); ctx.stroke()
    ctx.restore()

random.seed(7)
TWINK = [(random.uniform(60, 1020), random.uniform(250, 1700), random.uniform(0, 6), random.uniform(14, 26)) for _ in range(10)]
CONF = [(random.uniform(-1, 1), random.uniform(-1.4, -0.4), random.choice([PINK, YEL, (0.6, 0.85, 1), (0.75, 0.6, 1), (1, 1, 1)]), random.uniform(0, 6)) for _ in range(90)]
HEARTS = [(random.uniform(-260, 260), random.uniform(0.6, 1.1), random.uniform(0, 1)) for _ in range(9)]

STEPS = [  # (ini, fim, texto do chip)
    (7.4, 17.7, "PASSO 1 · CALDA"), (17.7, 22.5, "PASSO 2 · FORMA"),
    (22.5, 28.3, "PASSO 3 · LIQUIDIFICADOR"), (28.3, 34.9, "PASSO 4 · OVOS"),
    (34.9, 42.6, "PASSO 5 · BANHO-MARIA"), (42.6, 51.2, "PASSO 6 · DESENFORMAR"),
]
ING = [  # (t, ingrediente) – aparecem e ficam na lista lateral
    (9.8, "1 xícara de açúcar"), (24.3, "1 lata de leite condensado"),
    (26.3, "1 lata de leite"), (29.4, "3 ovos"),
]
EGG_T = [29.4, 30.9, 32.4]
DOLL = lambda t: t < 7.4 or 51.2 <= t < 59.25

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)

    # brilhinhos suaves sempre
    for (x, y, ph, r) in TWINK:
        a = max(0, math.sin(t * 2.2 + ph)) ** 3 * 0.8
        if a > 0.02: sparkle(ctx, x, y, r, a)

    # selo do canal
    if t < 59.25:
        _pw = pill(ctx, 40, 110, "@focusanimation1124", 38, PINK, center=False, s=1)
        heart(ctx, 40 + _pw + 34, 104, 26 + 3 * math.sin(t * 5), (1, 1, 1))
    # chip do passo
    for (a, b, txt) in STEPS:
        if a <= t < b:
            s = pop(t, a + 0.1)
            pill(ctx, W / 2, 240, txt, 44, (0.55, 0.42, 0.85), s=s)

    # ingredientes acumulando (canto direito superior), com contador de ovos
    shown = [(ti, txt) for ti, txt in ING if t >= ti and 7.4 <= t < 51.2]
    for k, (ti, txt) in enumerate(shown):
        s = pop(t, ti, 0.3)
        y = 340 + k * 78
        label = txt
        if txt == "3 ovos":
            n = sum(1 for e in EGG_T if t >= e)
            label = f"ovos {n}/3"
        w = pill(ctx, 1040, y, label, 36, (1, 1, 1), fg=(0.45, 0.25, 0.35), s=s, center=False) if False else None
        font(ctx, 36); ww = ctx.text_extents(label).x_advance + 40
        pill(ctx, 1040 - ww, y, label, 36, (1, 1, 1), fg=(0.45, 0.25, 0.35), s=s, center=False)
        heart(ctx, 1040 - ww - 26, y + 2, 18 * s)

    # "Hum, cheirinho de festa" e "faz carinho": coraçõezinhos subindo
    for (a, b, cx, cy) in [(14.8, 17.6, 540, 900), (19.6, 22.4, 540, 1000), (52.6, 55.0, 540, 760)]:
        if a <= t < b:
            for (dx, sp, ph) in HEARTS:
                u = ((t - a) * sp + ph) % 1.4
                if u > 1: continue
                heart(ctx, cx + dx + math.sin(u * 7 + ph * 5) * 30, cy - u * 520, 26 + 14 * ph, PINK, (1 - u) * 0.95)

    # ovinho assustado + "É PROMOÇÃO!"
    if 30.3 <= t < 34.9:
        s = pop(t, 30.3, 0.35)
        egg_face(ctx, 860, 1520 - 40 * math.sin(min(1, (t - 30.3) * 3) * math.pi / 2), 1.3 * s, t)
        if t >= 33.05:
            s2 = pop(t, 33.05, 0.3)
            starburst(ctx, 300, 1450, 170, s2, (1, 0.35, 0.45), math.sin(t * 4) * 0.12)
            s2 = max(s2, 0.02)
            ctx.save(); ctx.translate(300, 1450); ctx.rotate(-0.12 + math.sin(t * 4) * 0.12); ctx.scale(s2, s2)
            otext(ctx, "É", 0, -40, 54, fill=(1, 1, 1), stroke=(0.6, 0.1, 0.2), sw=8)
            otext(ctx, "PROMOÇÃO!", 0, 22, 50, fill=YEL, stroke=(0.6, 0.1, 0.2), sw=8)
            otext(ctx, "3 por 1", 0, 78, 38, fill=(1, 1, 1), stroke=(0.6, 0.1, 0.2), sw=7)
            ctx.restore()

    # banho-maria: relógio acelerado 1h30
    if 39.7 <= t < 42.6:
        s = pop(t, 39.7, 0.3)
        clock(ctx, 230, 1480, 95 * s, (t - 39.7) * 8, 0.95)
        if s > 0.5: pill(ctx, 230, 1620, "1h30", 46, PINK, s=s)
    # geladeira 4h
    if 42.9 <= t < 45.3:
        a = min(1, (t - 42.9) * 3) * min(1, (45.3 - t) * 3)
        for k in range(14):
            x = (k * 83 + 40) % W; y = ((t - 42.9) * 180 + k * 157) % 1500 + 260
            snow(ctx, x, y, 16 + (k % 3) * 6, a * 0.85)
        pill(ctx, 240, 1480, "4h geladeira", 44, (0.45, 0.7, 0.95), s=pop(t, 42.95))

    # prende a respiração: vinheta + 3,2,1
    if 48.1 <= t < 49.75:
        a = min(1, (t - 48.1) * 2.5)
        g = cairo.RadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1150)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.6 * a)
        ctx.set_source(g); ctx.paint()
        n = 3 - int((t - 48.2) / 0.5)
        if 1 <= n <= 3:
            ph = ((t - 48.2) % 0.5) / 0.5
            otext(ctx, str(n), W / 2, 760, 220 * (1.3 - 0.3 * ease(ph * 2)), fill=YEL, alpha=1 - ph * 0.6)
    # TCHARAM: confete
    if 49.7 <= t < 53.5:
        u = t - 49.7
        for (vx, vy, col, ph) in CONF:
            x = W / 2 + vx * 900 * u
            y = 1000 + vy * 1300 * u + 900 * u * u
            if 0 < y < H:
                ctx.save(); ctx.translate(x, y); ctx.rotate(u * 8 + ph)
                ctx.rectangle(-11, -6, 22, 12); ctx.set_source_rgba(*col, max(0, 1 - u / 3.8)); ctx.fill(); ctx.restore()
        if u < 1.8:
            s = pop(t, 49.72, 0.3)
            s = max(s, 0.02); ctx.save(); ctx.translate(W / 2, 620); ctx.scale(s, s); ctx.rotate(math.sin(u * 10) * 0.05)
            otext(ctx, "TCHARAM!", 0, 0, 150, fill=YEL, stroke=(0.55, 0.15, 0.35), sw=20)
            ctx.restore()

    # Comenta PUDIM: balão de comentário
    if 55.0 <= t < 59.25:
        s = pop(t, 55.0, 0.35)
        s = max(s, 0.02); ctx.save(); ctx.translate(780, 1020 + math.sin(t * 3) * 8); ctx.scale(s, s)
        rrect(ctx, -190, -70, 380, 140, 40); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(*PINK); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(-90, 66); ctx.line_to(-130, 120); ctx.line_to(-40, 66); ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        font(ctx, 64); ctx.set_source_rgb(*PINK); e = ctx.text_extents("PUDIM")
        ctx.move_to(-e.width / 2 - e.x_bearing + 20, 24); ctx.show_text("PUDIM")
        heart(ctx, -130, 0, 30)
        ctx.restore()

    # legendas palavra-a-palavra
    if t < 59.25:
        for (s0, e0, c) in CH:
            if s0 <= t < e0 and not (49.6 <= t < 51.2):
                y = 1560 if DOLL(t) else 1180
                sizes = 104
                txts = [re.sub(r'["“”]', '', w['text']).upper() for w in c]
                font(ctx, sizes)
                full = " ".join(txts)
                while ctx.text_extents(full).x_advance > 980 and sizes > 60:
                    sizes -= 4; font(ctx, sizes)
                sp = ctx.text_extents(" ").x_advance
                widths = [ctx.text_extents(x).x_advance for x in txts]
                tw = sum(widths) + sp * (len(txts) - 1)
                x = W / 2 - tw / 2
                sc = 0.85 + 0.15 * ease((t - s0) / 0.15)
                ctx.save(); ctx.translate(W / 2, y); ctx.scale(sc, sc); ctx.translate(-W / 2, -y)
                for w, tx, wd in zip(c, txts, widths):
                    if t >= w['start'] - 0.05:
                        act = w['start'] - 0.05 <= t < w['end'] + 0.1
                        col = YEL if act else (1, 1, 1)
                        jump = -10 * math.sin(min(1, (t - w['start'] + 0.05) / 0.18) * math.pi)
                        otext(ctx, tx, x, y + jump, sizes, fill=col, stroke=(0.08, 0.05, 0.08), sw=sizes * 0.2, center=False)
                    x += wd + sp
                ctx.restore()
                break

    # cartão final: receita pronta
    if t >= 59.25:
        u = t - 59.25
        a = min(1, u * 3)
        ctx.set_source_rgba(1, 0.95, 0.97, 0.55 * a); ctx.paint()
        s = pop(t, 59.3, 0.35)
        s = max(s, 0.02); ctx.save(); ctx.translate(W / 2, 980); ctx.scale(s, s)
        rrect(ctx, -440, -560, 880, 1080, 60); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgb(*PINK); ctx.set_line_width(10); ctx.stroke()
        otext(ctx, "RECEITA PRONTA!", 0, -440, 78, fill=PINK, stroke=(1, 1, 1), sw=4)
        otext(ctx, "Pudim de leite", 0, -350, 62, fill=(0.4, 0.25, 0.35), stroke=(1, 1, 1), sw=2)
        otext(ctx, "para sua festa", 0, -280, 50, fill=(0.55, 0.42, 0.85), stroke=(1, 1, 1), sw=2)
        items = ["1 xícara de açúcar (calda)", "1 lata de leite condensado", "1 lata de leite", "3 ovos",
                 "Banho-maria: 1h30", "Geladeira: 4 horas"]
        font(ctx, 42, bold=False)
        for k, it in enumerate(items):
            yy = -170 + k * 92
            if u > 0.25 + k * 0.12:
                heart(ctx, -340, yy - 12, 20)
                ctx.set_source_rgb(0.3, 0.2, 0.25); font(ctx, 42, bold=(k < 4)); ctx.move_to(-300, yy); ctx.show_text(it)
        otext(ctx, "com carinho, Chef Lia", 0, 440, 44, fill=PINK, stroke=(1, 1, 1), sw=2)
        ctx.restore()
        for k in range(6):
            heart(ctx, 120 + k * 168, 330 + 20 * math.sin(t * 3 + k), 26, PINK, a)

    return surf

if __name__ == "__main__":
    t0 = float(sys.argv[1]) if len(sys.argv) > 1 else None
    if t0 is not None and len(sys.argv) > 2:   # still de teste: overlay.py T out.png
        frame(t0).write_to_png(sys.argv[2]); sys.exit()
    out = sys.stdout.buffer
    for i in range(int(round(TOTAL * FPS))):
        out.write(bytes(frame(i / FPS).get_data()))
