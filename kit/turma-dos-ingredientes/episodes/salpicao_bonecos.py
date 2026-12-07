"""EPISÓDIO DE REFERÊNCIA (formato BONEQUINHOS): Salpicão da Tia Zezé.
Tia Zezé e Juninho são bonequinhos humanos 2D (scripts/dolls.py) que se movem o tempo todo: dançam, gesticulam,
arremessam os ingredientes reais na tigela, correm, choram, desmaiam e interagem entre si.
Fundo e comida são fotos realistas geradas por IA (tigela.png, pronto.png, cut_*.png) na pasta MEDIA."""

TITLE = "Salpicão da Tia Zezé"
ORDER = ["intro", "ingr", "p1", "p2", "p3", "end"]
PAD = 0.7
SCRIPT = {
    "intro": [("zeze", "Ô LÁ EM CASA! Hoje é dia de SALPICÃO, minha gente!", 0.9),
              ("juninho", "Tia Zezé... salpicão com uva-passa DE NOVO?", 0.4),
              ("zeze", "Quem não gosta de uva-passa... cata uma por uma, Juninho!", 0.3)],
    "ingr":  [("narr", "Anota aí: 2 peitos de frango cozidos e desfiados, 2 cenouras raladas, 1 maçã, 1 lata de milho, ½ xícara de uva-passa, 1 xícara de maionese, sal, salsinha e batata palha.", 0.5),
              ("juninho", "Batata palha eu já separei... dentro da minha boca.", 0.4),
              ("zeze", "JUNINHO! Larga esse pacote!", 0.3)],
    "p1":    [("narr", "Numa tigela grande, coloque o frango desfiado, a cenoura ralada, a maçã picadinha, o milho escorrido e a uva-passa.", 0.5),
              ("juninho", "A uva-passa entrou... eu vou desmaiar!", 0.5),
              ("zeze", "Desmaia depois que lavar a louça, meu filho!", 1.0)],
    "p2":    [("narr", "Agora a maionese: 1 xícara! Mistura tudo com carinho.", 0.5),
              ("zeze", "Mistura, mistura, que nem fofoca de família!", 0.9),
              ("juninho", "Tia, isso aí já virou novela!", 0.2)],
    "p3":    [("narr", "Acerte o sal, jogue a salsinha e leve pra geladeira por 1 hora.", 0.5),
              ("juninho", "Uma HORA?! Eu não aguento nem um minuto!", 0.8)],
    "end":   [("narr", "Na hora de servir, cubra com batata palha. Prontinho!", 0.5),
              ("zeze", "Salpicão da Tia Zezé! Segue o canal, que sempre temos receitas novas!", 1.6),
              ("juninho", "E sobra batata palha pra mim, né?", 0.3)],
}
NARRATOR = "zeze"
CAPTION_NAME = "TIA ZEZÉ"

# ---------------------------------------------------------------- mídia
import os as _os
MEDIA = _os.environ.get("MEDIA", "media")
_SURF = {}

def surf(name):
    """carrega PNG/JPG como superfície cairo (com alpha pré-multiplicado), com cache"""
    if name in _SURF: return _SURF[name]
    from PIL import Image
    import numpy as np
    im = Image.open(_os.path.join(MEDIA, name)).convert("RGBA")
    a = np.asarray(im).astype(np.float32)
    al = a[..., 3:4] / 255.0
    bgra = np.empty_like(a); bgra[..., 0] = a[..., 2] * al[..., 0]; bgra[..., 1] = a[..., 1] * al[..., 0]
    bgra[..., 2] = a[..., 0] * al[..., 0]; bgra[..., 3] = a[..., 3]
    data = bytearray(bgra.astype(np.uint8).tobytes())
    s = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4)
    _SURF[name] = (s, data)
    if len(_SURF) > 60:   # evita acumular quadros de vídeo
        for k in [k for k in _SURF if k.startswith("fr_")][:30]: _SURF.pop(k, None)
    return _SURF[name]

def cover(ctx, name, zoom=1.0, fx=0.5, fy=0.5, dx=0, dy=0, rot=0.0, alpha=1.0):
    """desenha a imagem cobrindo a tela 1080x1920 (com zoom/pan/rotação)"""
    s, _ = surf(name); iw, ih = s.get_width(), s.get_height()
    sc = max(W / iw, H / ih) * zoom
    ctx.save(); ctx.translate(W / 2 + dx, H / 2 + dy); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.translate(-iw * fx, -ih * fy); ctx.set_source_surface(s, 0, 0); ctx.paint_with_alpha(alpha); ctx.restore()

def cutout(ctx, name, x, y, w, rot=0.0, alpha=1.0):
    if w < 4 or alpha <= 0.01: return
    s, _ = surf(name); iw, ih = s.get_width(), s.get_height(); sc = w / iw
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc); ctx.translate(-iw / 2, -ih / 2)
    ctx.set_source_surface(s, 0, 0); ctx.paint_with_alpha(alpha); ctx.restore()

def clip_frame(ctx, clip, t, t0, n):
    k = int(clamp((t - t0) * 30, 0, n - 1)) + 1
    cover(ctx, f"{clip}/{k:04d}.jpg")

def flash(ctx, t, t0, d=0.12):
    if t0 <= t < t0 + d:
        ctx.set_source_rgba(1, 1, 1, 1 - (t - t0) / d); ctx.paint()

def person(ctx, who, t, t0, punch=False):
    """retrato com zoom lento (Ken Burns); punch = zoom rápido + tremida (grito)"""
    u = max(0, t - t0)
    z = 1.13 + 0.025 * u
    dx = dy = 0
    if punch:
        z += 0.25 * ease_out(clamp(u / 0.25)); dx = 14 * math.sin(t * 70) * max(0, 1 - u / 1.2); dy = 10 * math.cos(t * 60) * max(0, 1 - u / 1.2)
    cover(ctx, "zeze.png" if who == "zeze" else "juninho_clean.png", z, 0.5, 0.46, dx, dy)

def vignette(ctx, a=0.35):
    g = cairo.RadialGradient(W / 2, H / 2, 500, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a)
    ctx.set_source(g); ctx.paint()

def title_tag(ctx, t, text="SALPICÃO DA TIA ZEZÉ", y=250, size=78):
    q = back_out(clamp(t / 0.5))
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(q, q); ctx.rotate(-0.03)
    text_c(ctx, text, 0, 0, size, RED, outline=(1, 1, 1), ow=20); ctx.restore()

# geometria da tigela de vidro na foto tigela.png (tela 1080x1920)
BOWL = dict(cx=561, cy=1127, rx=431, ry=172, bottom=1600)

def bowl_clip(ctx):
    b = BOWL
    ctx.new_path(); ctx.rectangle(b["cx"] - b["rx"] + 8, 700, 2 * b["rx"] - 16, b["cy"] - 700)
    ctx.new_sub_path(); ellipse(ctx, b["cx"], b["cy"], b["rx"] - 10, b["ry"] - 6)
    ctx.new_sub_path(); ctx.save(); ctx.translate(b["cx"], b["cy"]); ctx.scale(b["rx"] - 14, b["bottom"] - b["cy"] - 20)
    ctx.arc(0, 0, 1, 0, math.pi); ctx.restore()
    ctx.clip()

def glass_front(ctx, a=0.3):
    """repinta a parede frontal do vidro por cima da comida (efeito de vidro)"""
    b = BOWL
    ctx.save(); ctx.new_path(); ctx.translate(b["cx"], b["cy"]); ctx.scale(b["rx"], b["bottom"] - b["cy"])
    ctx.arc(0, 0, 1, 0, math.pi); ctx.restore(); ctx.save(); ctx.clip()
    cover(ctx, "tigela.png", alpha=a); ctx.restore()
    ctx.new_path()

# ingredientes que já estão na tigela: (arquivo, x, y, largura)
SPOTS = {"frango": (470, 1215, 430), "cenoura": (680, 1210, 380), "maca": (560, 1260, 330),
         "milho": (420, 1290, 300), "passas": (700, 1295, 280)}
SALAD_ORDER = ["frango", "cenoura", "maca", "milho", "passas"]

def salad(ctx, t, landed, mixed=0.0, spin=0.0):
    """desenha a comida dentro da tigela; mixed 0..1 vira uma massa cremosa"""
    ctx.save(); bowl_clip(ctx)
    for n in SALAD_ORDER:
        if n not in landed: continue
        x, y, w = SPOTS[n]
        if mixed > 0:
            a = spin + SALAD_ORDER.index(n) * 1.25
            x = lerp(x, BOWL["cx"] + 120 * math.cos(a), mixed * 0.6); y = lerp(y, 1240 + 40 * math.sin(a), mixed * 0.6)
        cutout(ctx, f"cut_{n}.png", x, y, w, rot=spin * 0.3)
    if mixed > 0:
        ctx.set_source_rgba(0.98, 0.95, 0.84, 0.45 * mixed); ellipse(ctx, BOWL["cx"], 1235, 380, 120); ctx.fill()
        for k in range(5):   # pedacinhos aparecendo na massa
            for n in SALAD_ORDER:
                if n in landed:
                    a = spin * 0.8 + k * 1.3 + SALAD_ORDER.index(n)
                    cutout(ctx, f"cut_{n}.png", BOWL["cx"] + 260 * math.cos(a) * (0.3 + 0.14 * k), 1235 + 70 * math.sin(a) * (0.3 + 0.14 * k),
                           120, rot=a, alpha=0.9 * mixed)
    ctx.restore()

def drop_in(ctx, name, p, target, w, start=(540, 380)):
    """ingrediente cai/pula de cima para dentro da tigela"""
    if p <= 0 or p >= 1: return
    x, y = lerp(start[0], target[0], ease_in_out(p)), lerp(start[1], target[1], p * p) - math.sin(p * math.pi) * 140
    cutout(ctx, f"cut_{name}.png", x, y, w * (1.15 - 0.15 * p), rot=(1 - p) * 0.6)

def step_items(np_, n, a=0.08, b=0.92):
    """progresso (0..1) de cada um dos n itens ao longo da narração"""
    out = []
    for i in range(n):
        s = a + (b - a) * i / n; e = s + (b - a) / n * 0.8
        out.append(clamp((np_ - s) / (e - s)))
    return out


# ---------------------------------------------------------------- utensílios
def cloth(ctx, x, y, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.6 * math.sin(t * 16))
    ctx.move_to(0, 0); ctx.curve_to(40, -30, 90, 10, 110, 50); ctx.curve_to(70, 60, 30, 90, -10, 70); ctx.close_path()
    fill_stroke(ctx, (1, 1, 1), 5)
    ctx.set_source_rgba(*RED, 0.8)
    for k in range(4): ctx.rectangle(5 + k * 22, 0 + k * 12, 12, 40); ctx.fill()
    ctx.restore()

def mayo_cup(ctx, x, y, tilt, full=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    ctx.move_to(-40, -60); ctx.line_to(40, -60); ctx.line_to(32, 40); ctx.line_to(-32, 40); ctx.close_path(); fill_stroke(ctx, hexc('e8f2ff'), 5)
    if full > 0:
        ctx.move_to(-36, -60 + 90 * (1 - full)); ctx.line_to(36, -60 + 90 * (1 - full)); ctx.line_to(32, 38); ctx.line_to(-32, 38); ctx.close_path()
        ctx.set_source_rgb(*hexc('fbf3d6')); ctx.fill()
    ctx.restore()

def spoon(ctx, hx, hy, tx, ty):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(22); ctx.set_source_rgb(*INK); ctx.move_to(hx, hy); ctx.line_to(tx, ty); ctx.stroke()
    ctx.set_line_width(14); ctx.set_source_rgb(*hexc('c08a52')); ctx.move_to(hx, hy); ctx.line_to(tx, ty); ctx.stroke()
    a = math.atan2(ty - hy, tx - hx); ctx.save(); ctx.translate(tx, ty); ctx.rotate(a); ellipse(ctx, 20, 0, 46, 28); fill_stroke(ctx, hexc('c08a52'), 5); ctx.restore()

def shaker(ctx, x, y, t):
    ctx.save(); ctx.translate(x, y + 10 * math.sin(t * 40)); ctx.rotate(2.6)
    rrect(ctx, -30, -50, 60, 100, 16); fill_stroke(ctx, (1, 1, 1), 5); ctx.rectangle(-30, -50, 60, 26); ctx.set_source_rgb(*hexc('b8bfca')); ctx.fill()
    text_c(ctx, "SAL", 0, 25, 22, BLUE); ctx.restore()

def blurred_kitchen(ctx, t, zoom=1.25):
    cover(ctx, "tigela.png", zoom + 0.01 * t, 0.5, 0.35)
    ctx.set_source_rgba(1, 0.96, 0.9, 0.35); ctx.paint()

def set_bub(zeze_c, zeze_tail, jun_c, jun_tail):
    BUB["zeze"] = dict(c=zeze_c, tail=zeze_tail, col=(1, 1, 1))
    BUB["juninho"] = dict(c=jun_c, tail=jun_tail, col=(0.9, 1, 0.92))

def sp(name, t, who): return speaking(name, t, who)

ZX, JX, FY, DS = 200, 880, 1660, 0.78   # posições padrão nos passos (pés no balcão)

def stars_over(ctx, x, y, t):
    for k in range(3):
        a = t * 4 + k * 2.09; star(ctx, x + 90 * math.cos(a), y + 26 * math.sin(a), 24)

# ================================================================ cenas
def s_intro(ctx, t, T):
    s0, d0, e0 = Ln("intro", 0); s1, d1, e1 = Ln("intro", 1); s2, d2, e2 = Ln("intro", 2)
    blurred_kitchen(ctx, t)
    title_tag(ctx, t, "SALPICÃO DA TIA ZEZÉ", 250, 76)
    # Tia Zezé entra dançando
    win = ease_out(clamp(t / 0.9)); zx = lerp(-250, 330, win)
    zmood = "laugh" if t > s2 else ("happy" if t < s1 else "sly")
    zarmR = "dance" if t < s1 else ("talk" if t < s2 else None)
    tgtR = (820, 1250) if t > s2 else None
    draw_doll(ctx, ZEZE, zx, 1780, t, s=1.0, mood=zmood, talk=sp("intro", t, "zeze"), armL="dance" if t < s1 else "hip",
              armR=zarmR or "talk", targetR=tgtR, walk=1 - win, bounce=2.2 if t < e0 else 1.2, look=(1, 0) if t > s1 else (0, 0))
    # Juninho surge de baixo comendo batata palha
    jin = ease_out(clamp((t - (s1 - 0.6)) / 0.5)) if t > s1 - 0.6 else 0
    if jin > 0:
        jy = lerp(2500, 1780, jin)
        draw_doll(ctx, JUNINHO, 790, jy, t, s=0.95, mood="scared" if t < e1 else "sly", talk=sp("intro", t, "juninho"),
                  armL="face" if t < e1 else "mouth", armR="front", look=(-1, 0), cheeks_full=1.0 if t > e1 + 0.2 and not sp("intro", t, "juninho") else 0,
                  hold=lambda c, x, y: croc_bag(c, x, y - 50, 0.9, 0.2), seed=2)
    set_bub((360, 760), (330, 1080), (720, 760), (780, 1080))
    draw_dialogue(ctx, "intro", t)

ING = [("frango", "2 peitos de frango desfiados"), ("cenoura", "2 cenouras raladas"), ("maca", "1 maçã"),
       ("milho", "1 lata de milho"), ("passas", "½ xícara de uva-passa"), ("maionese", "1 xícara de maionese"),
       ("salsinha", "Sal e salsinha"), ("batata", "Batata palha")]

def s_ingr(ctx, t, T):
    n0, nd, ne = Ln("ingr", 0); j0, jd, je = Ln("ingr", 1); z0, zd, ze = Ln("ingr", 2)
    blurred_kitchen(ctx, t, 1.15)
    p = ease_out(t / 0.45); np_ = narr_progress("ingr", t)
    ctx.save(); ctx.translate(0, (1 - p) * -900)
    rrect(ctx, 60, 140, W - 120, 940, 40); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgb(*INK); ctx.stroke()
    font(ctx, 40); pw = ctx.text_extents("INGREDIENTES").x_advance + 70
    rrect(ctx, W / 2 - pw / 2, 110, pw, 70, 35); fill_stroke(ctx, RED, 6); text_c(ctx, "INGREDIENTES", W / 2, 160, 40, (1, 1, 1))
    cur_y = None
    for i, (k, label) in enumerate(ING):
        ti = 0.04 + i / len(ING) * 0.9
        q = back_out(clamp((np_ - ti) / 0.05)) if t > n0 else 0
        if q <= 0: continue
        y = 255 + i * 106
        if ti <= np_ < ti + 0.9 / len(ING) and t < ne:
            ctx.set_source_rgba(*hexc('ffd84d'), 0.6); rrect(ctx, 90, y - 56, W - 180, 96, 22); ctx.fill(); cur_y = y
        cutout(ctx, f"cut_{k}.png", 170, y - 10, 110 * q, rot=0.1 * math.sin(t * 3 + i))
        font(ctx, 42); ctx.set_source_rgba(*INK, clamp(q)); ctx.move_to(260, y + 4); ctx.show_text(label)
    ctx.restore()
    # Tia Zezé aponta cada item; depois corre atrás do Juninho e toma o pacote
    run = ease_in_out(clamp((t - z0 + 0.2) / 0.6)) if t > z0 - 0.2 else 0
    zx = lerp(200, 640, run)
    got = t > z0 + 0.45
    draw_doll(ctx, ZEZE, zx, 1640, t, s=0.66, mood="angry" if t > z0 - 0.2 else "happy", talk=sp("ingr", t, "zeze"),
              armL="hip" if t < z0 else "up", armR="talk", targetR=(400, cur_y) if cur_y and t < ne else None, walk=1 if 0 < run < 1 else 0,
              look=(1, -1) if t < ne else (1, 0), bounce=1.5, hold=(lambda c, x, y: croc_bag(c, x, y - 40, 0.6, -0.4)) if got else None)
    eating = t < z0 + 0.4
    jx = 880 + (30 * math.sin(t * 30) if t > z0 + 0.4 else 0)
    draw_doll(ctx, JUNINHO, jx, 1640, t, s=0.62, mood="cry" if got else ("sly" if t > j0 else "happy"), talk=sp("ingr", t, "juninho"),
              armL="mouth" if eating else "face", armR="front" if eating else "face", cheeks_full=1.0 if (eating and not sp("ingr", t, "juninho") and t > n0 + 1) else 0,
              tears=1.0 if got else 0, look=(-1, 0), seed=2, hold=(lambda c, x, y: croc_bag(c, x, y - 40, 0.6, 0.2)) if eating else None)
    set_bub((330, 1170), (230, 1300), (720, 1170), (860, 1300))
    draw_dialogue(ctx, "ingr", t)

def throw_items(ctx, t, name, order, spots, sizes, a=0.08, b=0.92, hand=None):
    """Tia Zezé arremessa cada ingrediente da mão dela para dentro da tigela"""
    np_ = narr_progress(name, t)
    pr = step_items(np_, len(order), a, b)
    return pr

def s_p1(ctx, t, T):
    n0, nd, ne = Ln("p1", 0); j0, jd, je = Ln("p1", 1); z0 = Ln("p1", 2)[0]
    cover(ctx, "tigela.png", 1.0 + 0.008 * t); header(ctx, t, "PASSO 1", "Frango, cenoura, maçã, milho e uva-passa na tigela")
    pr = step_items(narr_progress("p1", t), 5)
    landed = [n for n, p in zip(SALAD_ORDER, pr) if p >= 1]
    salad(ctx, t, landed)
    # quem está para ser jogado agora
    cur = next((i for i, p in enumerate(pr) if 0 < p < 1), None)
    nxt = next((i for i, p in enumerate(pr) if p == 0), None)
    windup = cur is None and nxt is not None and t > n0
    tgtR = None
    if cur is not None: tgtR = (lerp(260, 420, pr[cur]), lerp(1250, 1100, pr[cur]))   # braço acompanha o arremesso
    elif windup: tgtR = (200 + 30 * math.sin(t * 9), 1150)
    hz = draw_doll(ctx, ZEZE, ZX, FY, t, s=DS, mood="laugh" if t > z0 else "happy", talk=sp("p1", t, "zeze"),
                   armL="hip" if t < z0 else "heart", armR="talk" if t > ne else "rest", targetR=tgtR, bounce=1.6, look=(1, -1))
    if windup and t < ne:   # ingrediente na mão, pronto para ser jogado
        cutout(ctx, f"cut_{SALAD_ORDER[nxt]}.png", hz["R"][0], hz["R"][1] - 30, 150, rot=0.3 * math.sin(t * 6))
    for i, (n, p) in enumerate(zip(SALAD_ORDER, pr)):
        x, y, w = SPOTS[n]; drop_in(ctx, n, p, (x, y), w, start=(300, 1150))
    glass_front(ctx)
    labels = ["2 PEITOS DE FRANGO", "2 CENOURAS", "1 MAÇÃ PICADA", "1 LATA DE MILHO", "½ XÍCARA DE PASSAS"]
    ci = max([i for i, p in enumerate(pr) if p > 0], default=-1)
    if ci >= 0 and t < j0: counter(ctx, ci + 1, 5, labels[ci], (t - n0) * 2, y=520)
    # Juninho: admira, vê a uva-passa e DESMAIA
    faint = je + 0.05
    f = ease_in_out(clamp((t - faint) / 0.4)) if t > faint else 0
    jm = "dizzy" if t > faint else ("scared" if pr[4] > 0 else "happy")
    draw_doll(ctx, JUNINHO, JX - 40 * f, FY, t, s=DS, mood=jm, talk=sp("p1", t, "juninho"), armL="face" if pr[4] > 0 else "rest",
              armR="up" if 0 < pr[4] and t < faint else "rest", rot=-1.45 * f, bounce=0 if f > 0 else 1.2, look=(-1, -1), seed=2,
              sweat=pr[4] > 0 and t < faint)
    if f >= 1: stars_over(ctx, JX - 260, FY - 140, t)
    if t > z0:   # Tia Zezé abana o sobrinho com o pano de prato, rindo
        pass
    set_bub((340, 1060), (220, 1250), (700, 1060), (880, 1250))
    draw_dialogue(ctx, "p1", t)

def s_p2(ctx, t, T):
    n0, nd, ne = Ln("p2", 0); z0, zd, ze = Ln("p2", 1); j0 = Ln("p2", 2)[0]
    cover(ctx, "tigela.png", 1.0 + 0.008 * t); header(ctx, t, "PASSO 2", "1 xícara de maionese e misture bem")
    np_ = narr_progress("p2", t)
    mayo = clamp((np_ - 0.05) / 0.35); mixp = 1 if t > ne else clamp((np_ - 0.45) / 0.5)
    stirring = mixp > 0
    salad(ctx, t, SALAD_ORDER, mixed=mixp, spin=t * 2.2 if stirring else 0)
    if mayo > 0 and mixp < 0.6:
        ctx.save(); bowl_clip(ctx); cutout(ctx, "cut_maionese.png", 560, 1200 + 40 * (1 - min(1, mayo * 1.5)), 330 * min(1, mayo * 1.3), alpha=1 - mixp / 0.6); ctx.restore()
    glass_front(ctx)
    zx = 300
    sx_, sy_ = BOWL["cx"] + 140 * math.cos(t * 6), 1170 + 35 * math.sin(t * 6)
    if stirring: tgt = (sx_ - 140, sy_ - 230)
    elif t > n0: tgt = (430, 1030)   # segurando a xícara sobre a tigela
    else: tgt = None
    hz = draw_doll(ctx, ZEZE, zx, FY, t, s=DS, mood="laugh" if stirring else "happy", talk=sp("p2", t, "zeze"),
                   armL="dance" if t > z0 else "hip", armR="rest", targetR=tgt, bounce=2.4 if stirring else 1.4, look=(1, -1))
    if stirring: spoon(ctx, hz["R"][0], hz["R"][1], sx_, sy_)
    elif t > n0:
        tilt = 1.9 * clamp(mayo * 2) if mayo < 0.9 else 1.9
        mayo_cup(ctx, hz["R"][0] + 20, hz["R"][1] - 40, tilt, full=1 - mayo)
        if 0.1 < mayo < 0.9:
            ctx.set_source_rgba(*hexc('fbf3d6'), 1); ctx.set_line_width(26); ctx.move_to(hz["R"][0] + 70, hz["R"][1] - 20)
            ctx.curve_to(hz["R"][0] + 90, hz["R"][1] + 40, 540, 1080, 560, 1190); ctx.stroke()
    if 0 < mayo and mixp < 0.3: counter(ctx, 1, 1, "XÍCARA DE MAIONESE", (t - n0) * 2, y=520)
    elif mixp > 0 and t < z0: counter(ctx, 1, 0, "MISTURA COM CARINHO!", (t - n0 - nd * 0.45) * 2, y=520)
    # Juninho dança junto e faz drama de novela
    novela = t > j0 - 0.2
    draw_doll(ctx, JUNINHO, JX, FY, t, s=DS, mood="cry" if novela else ("laugh" if stirring else "happy"), talk=sp("p2", t, "juninho"),
              armL="heart" if novela else ("dance" if stirring else "rest"), armR="heart" if novela else ("dance" if stirring else "wave"),
              tears=0.8 if novela else 0, bounce=2.4 if stirring and not novela else 1.0, look=(-1, 0), seed=2)
    set_bub((360, 1060), (300, 1250), (720, 1060), (880, 1250))
    draw_dialogue(ctx, "p2", t)

def s_p3(ctx, t, T):
    n0, nd, ne = Ln("p3", 0); j0, jd, je = Ln("p3", 1)
    cover(ctx, "tigela.png", 1.0 + 0.008 * t); header(ctx, t, "PASSO 3", "Sal, salsinha e 1 hora na geladeira")
    np_ = narr_progress("p3", t)
    salt = clamp((np_ - 0.02) / 0.3); sals = clamp((np_ - 0.3) / 0.25); fridge = 1 if t > ne else clamp((np_ - 0.6) / 0.35)
    salad(ctx, t, SALAD_ORDER, mixed=1, spin=0.4)
    if sals >= 1:
        ctx.save(); bowl_clip(ctx); cutout(ctx, "cut_salsinha.png", 560, 1190, 300); ctx.restore()
    tgt = (430, 1000) if 0 < salt < 1 else ((lerp(300, 420, sals), lerp(1200, 1080, sals)) if 0 < sals < 1 else None)
    hz = draw_doll(ctx, ZEZE, ZX + 60, FY, t, s=DS, mood="sly" if fridge > 0 else "happy", talk=sp("p3", t, "zeze"),
                   armL="hip", armR="rest", targetR=tgt, bounce=1.5, look=(1, -1))
    if 0 < salt < 1:
        shaker(ctx, hz["R"][0] + 10, hz["R"][1] - 30, t)
        rnd = random.Random(int(t * 20))
        for _ in range(30):
            ctx.set_source_rgba(1, 1, 1, 0.95); ctx.arc(hz["R"][0] + 40 + rnd.uniform(-60, 120), hz["R"][1] + rnd.uniform(0, 260), 4, 0, 2 * math.pi); ctx.fill()
    drop_in(ctx, "salsinha", sals, (560, 1190), 300, start=(hz["R"][0], hz["R"][1]))
    glass_front(ctx)
    if fridge > 0:
        ctx.set_source_rgba(0.85, 0.93, 1, 0.3 * clamp(fridge * 3)); ctx.paint()
        q = back_out(clamp(fridge * 4))
        ctx.save(); ctx.translate(W / 2, 880); ctx.scale(q * 0.85, q * 0.85)
        ctx.arc(0, 0, 170, 0, 2 * math.pi); fill_stroke(ctx, (1, 1, 1), 10)
        for k in range(12):
            a = k / 12 * 2 * math.pi; ctx.move_to(140 * math.cos(a), 140 * math.sin(a)); ctx.line_to(158 * math.cos(a), 158 * math.sin(a))
        ctx.set_line_width(8); ctx.set_source_rgb(*INK); ctx.stroke()
        for L, spd, wd in ((110, 1, 12), (70, 1 / 12, 16)):
            a = -math.pi / 2 + min(fridge, 1) * 2 * math.pi * 12 * spd + (t - ne) * 3 * spd * (t > ne)
            ctx.move_to(0, 0); ctx.line_to(L * math.cos(a), L * math.sin(a)); ctx.set_line_width(wd); ctx.stroke()
        ctx.restore()
        text_c(ctx, "1 HORA NA GELADEIRA", W / 2, 1110, 62, BLUE, outline=(1, 1, 1), ow=16)
    elif salt > 0:
        counter(ctx, 1, 0, "SAL E SALSINHA", (t - n0) * 2, y=520)
    # Juninho cai de joelhos chorando
    drama = t > j0 - 0.2
    draw_doll(ctx, JUNINHO, JX, FY + (40 if drama else 0), t, s=DS, mood="cry" if drama else "happy", talk=sp("p3", t, "juninho"),
              armL="up" if drama else "rest", armR="up" if drama else "rest", tears=1 if drama else 0, rot=0.1 * math.sin(t * 8) if drama else 0,
              look=(-1, -1), seed=2)
    set_bub((360, 1060), (260, 1250), (700, 1060), (880, 1250))
    draw_dialogue(ctx, "p3", t)

def s_end(ctx, t, T):
    n0, nd, ne = Ln("end", 0); z0, zd, ze = Ln("end", 1); j0 = Ln("end", 2)[0]
    ready = n0 + nd + 0.3
    if t < ready:
        cover(ctx, "tigela.png", 1.0 + 0.008 * t); header(ctx, t, "PRA SERVIR", "Cubra com batata palha")
        bp = clamp((narr_progress("end", t) - 0.2) / 0.55)
        salad(ctx, t, SALAD_ORDER, mixed=1, spin=0.4)
        ctx.save(); bowl_clip(ctx); cutout(ctx, "cut_salsinha.png", 560, 1190, 300)
        if bp >= 1: cutout(ctx, "cut_batata.png", 560, 1130, 520)
        ctx.restore()
        # o Juninho é obrigado a despejar o pacote dele em cima (triste)
        hj = draw_doll(ctx, JUNINHO, 820, FY, t, s=DS, mood="cry", tears=0.6, armL="face", armR="rest",
                       targetR=(700, 1000) if bp > 0 else None, look=(-1, -1), seed=2,
                       hold=lambda c, x, y: croc_bag(c, x, y - 40, 0.75, -2.2 if bp > 0 else 0.2))
        drop_in(ctx, "batata", bp, (560, 1130), 520, start=(hj["R"][0] - 60, hj["R"][1]))
        glass_front(ctx, 0.2)
        draw_doll(ctx, ZEZE, ZX, FY, t, s=DS, mood="laugh", talk=sp("end", t, "zeze"), armL="hip", armR="talk",
                  targetR=(700, 1150), look=(1, 0), bounce=1.6)
        if bp > 0: counter(ctx, 1, 0, "BATATA PALHA POR CIMA", (t - n0) * 2, y=520)
    else:
        u = t - ready
        cover(ctx, "pronto.png", 1.16 - 0.03 * clamp(u / 6), 0.5, 0.46); flash(ctx, t, ready, 0.25)
        title_tag(ctx, u, "RECEITA PRONTA!", 260, 104)
        q = back_out(clamp((u - 0.4) / 0.4))
        ctx.save(); ctx.translate(W / 2, 380); ctx.scale(q, q); text_c(ctx, "Salpicão para sua festa", 0, 0, 64, GREEN, outline=(1, 1, 1), ow=18); ctx.restore()
        for i in range(6):
            a = 0.5 + 0.5 * math.sin(t * 6 + i * 1.3); ang = i / 6 * 2 * math.pi
            sparkle(ctx, 540 + 430 * math.cos(ang), 900 + 300 * math.sin(ang), 24 * a + 8, a)
        enter = ease_out(clamp(u / 0.6))
        draw_doll(ctx, ZEZE, lerp(-200, 260, enter), 1720, t, s=0.72, mood="laugh" if not sp("end", t, "zeze") else "happy",
                  talk=sp("end", t, "zeze"), armL="dance", armR="dance" if not sp("end", t, "zeze") else "wave", bounce=2.6, walk=1 - enter)
        eat = t > j0 + 1.2
        draw_doll(ctx, JUNINHO, lerp(1300, 820, enter), 1720, t, s=0.7, mood="sly" if t > j0 else "laugh", talk=sp("end", t, "juninho"),
                  armL="dance" if t < j0 else "mouth", armR="dance" if t < j0 else "front", bounce=2.6, walk=1 - enter, seed=2,
                  cheeks_full=1.0 if eat else 0, hold=(lambda c, x, y: croc_bag(c, x, y - 40, 0.6, 0.2)) if t > j0 else None)
        qq = back_out(clamp((t - j0 - 1.6) / 0.4))
        if qq > 0:
            ctx.save(); ctx.translate(W / 2, 520); ctx.scale(qq, qq); text_c(ctx, "SEGUE O CANAL!", 0, 0, 90, RED, outline=(1, 1, 1), ow=22); ctx.restore()
        set_bub((360, 1080), (260, 1260), (720, 1080), (820, 1260))
    draw_dialogue(ctx, "end", t)

SCENE_FUNCS = {"intro": s_intro, "ingr": s_ingr, "p1": s_p1, "p2": s_p2, "p3": s_p3, "end": s_end}

def sfx_events(Ln, starts, T):
    ev = [dict(sfx="pop", t=max(0, starts[n] - 0.12), gain=0.5) for n in ORDER[1:]]
    ev.append(dict(sfx="sparkle", t=0.1, gain=0.5))
    s1 = Ln("intro", 1)[0]; ev.append(dict(sfx="pop", t=s1 - 0.4, gain=0.6))
    n0, nd, _ = Ln("ingr", 0)
    ev += [dict(sfx="pop", t=n0 + nd * (0.04 + i / 8 * 0.9), gain=0.3) for i in range(8)]
    z0 = Ln("ingr", 2)[0]; ev.append(dict(sfx="trip", t=z0 + 0.4, gain=0.45, kind="peak"))
    n0, nd, _ = Ln("p1", 0)
    for i in range(5):
        s = 0.08 + 0.84 * i / 5; e = s + 0.84 / 5 * 0.8
        ev.append(dict(sfx="plop", t=n0 + nd * e, gain=0.6, kind="peak"))
    ev.append(dict(sfx="faint", t=Ln("p1", 1)[2] + 0.45, gain=0.7, kind="peak"))
    n0, nd, _ = Ln("p2", 0); ev.append(dict(sfx="plop", t=n0 + nd * 0.3, gain=0.8, kind="peak"))
    n0, nd, _ = Ln("p3", 0); ev.append(dict(sfx="plop", t=n0 + nd * 0.55, gain=0.5, kind="peak")); ev.append(dict(sfx="sparkle", t=n0 + nd * 0.6, gain=0.5))
    n0, nd, ne = Ln("end", 0); ev.append(dict(sfx="crack", t=n0 + nd * 0.5, gain=0.4, kind="peak")); ev.append(dict(sfx="sparkle", t=ne + 0.3, gain=0.7))
    return ev
