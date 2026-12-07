"""EPISÓDIO REALISTA de referência: Salpicão da Tia Zezé.
Elenco realista fixo: Tia Zezé (cozinheira escandalosa) e Juninho (sobrinho guloso e atrapalhado).
Fotos realistas geradas por IA (retratos, ingredientes recortados, tigela, prato pronto) + 2 clipes da Tia Zezé
falando com sincronia labial (OmniHuman). Ingredientes reais entram PULANDO na tigela com contador,
a Tia Zezé narra cada passo e no fim aparece a receita pronta.
Pasta de mídia: variável de ambiente MEDIA (padrão ./media) com: zeze.png, juninho.png, tigela.png, pronto.png,
cut_<ingrediente>.png (fundo transparente) e fr_z0/ fr_z5/ (quadros jpg a 30 fps dos clipes falados)."""

TITLE = "Salpicão da Tia Zezé"
ORDER = ["intro", "ingr", "p1", "p2", "p3", "end"]
PAD = 0.6
SCRIPT = {
    "intro": [("zeze", "Ô LÁ EM CASA! Hoje é dia de SALPICÃO, minha gente!", 0.3),
              ("juninho", "Tia Zezé... salpicão com uva-passa DE NOVO?", 0.3),
              ("zeze", "Quem não gosta de uva-passa... cata uma por uma, Juninho!", 0.3)],
    "ingr":  [("narr", "Anota aí: 2 peitos de frango cozidos e desfiados, 2 cenouras raladas, 1 maçã, 1 lata de milho, ½ xícara de uva-passa, 1 xícara de maionese, sal, salsinha e batata palha.", 0.5),
              ("juninho", "Batata palha eu já separei... dentro da minha boca.", 0.4),
              ("zeze", "JUNINHO! Larga esse pacote!", 0.2)],
    "p1":    [("narr", "Numa tigela grande, coloque o frango desfiado, a cenoura ralada, a maçã picadinha, o milho escorrido e a uva-passa.", 0.5),
              ("juninho", "A uva-passa entrou... eu vou desmaiar!", 0.6),
              ("zeze", "Desmaia depois que lavar a louça, meu filho!", 0.9)],
    "p2":    [("narr", "Agora a maionese: 1 xícara! Mistura tudo com carinho.", 0.5),
              ("zeze", "Mistura, mistura, que nem fofoca de família!", 1.2),
              ("juninho", "Tia, isso aí já virou novela!", 0.2)],
    "p3":    [("narr", "Acerte o sal, jogue a salsinha e leve pra geladeira por 1 hora.", 0.5),
              ("juninho", "Uma HORA?! Eu não aguento nem um minuto!", 1.0)],
    "end":   [("narr", "Na hora de servir, cubra com batata palha. Prontinho!", 0.5),
              ("zeze", "Salpicão da Tia Zezé! Segue o canal, que sempre temos receitas novas!", 1.4),
              ("juninho", "E sobra batata palha pra mim, né?", 0.3)],
}
CAPTION_NAME = "TIA ZEZÉ"
if "BUB" in globals():   # só existe quando roda dentro do engine
    BUB["zeze"] = dict(c=(540, 1480), tail=(560, 1180), col=(1, 1, 1))
    BUB["juninho"] = dict(c=(540, 1480), tail=(500, 1150), col=(0.9, 1, 0.92))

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

# ================================================================ cenas
def s_intro(ctx, t, T):
    s0, d0, e0 = Ln("intro", 0); s1, d1, e1 = Ln("intro", 1); s2 = Ln("intro", 2)[0]
    if t < s1 - 0.1:
        clip_frame(ctx, "fr_z0", t, s0, 107); vignette(ctx, 0.25); title_tag(ctx, t)
    elif t < s2 - 0.1:
        person(ctx, "juninho", t, s1 - 0.1); flash(ctx, t, s1 - 0.1)
    else:
        person(ctx, "zeze", t, s2 - 0.1); flash(ctx, t, s2 - 0.1)
    draw_dialogue(ctx, "intro", t)

ING = [("frango", "2 peitos de frango desfiados"), ("cenoura", "2 cenouras raladas"), ("maca", "1 maçã"),
       ("milho", "1 lata de milho"), ("passas", "½ xícara de uva-passa"), ("maionese", "1 xícara de maionese"),
       ("salsinha", "Sal e salsinha"), ("batata", "Batata palha")]

def s_ingr(ctx, t, T):
    n0, nd, ne = Ln("ingr", 0); j0 = Ln("ingr", 1)[0]; z0 = Ln("ingr", 2)[0]
    if t < j0 - 0.1:
        cover(ctx, "tigela.png", 1.08 + 0.01 * t); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.paint()
        p = ease_out(t / 0.45)
        ctx.save(); ctx.translate(0, (1 - p) * -900)
        rrect(ctx, 60, 150, W - 120, 1050, 40); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_line_width(7); ctx.set_source_rgb(*INK); ctx.stroke()
        font(ctx, 40); pw = ctx.text_extents("INGREDIENTES").x_advance + 70
        rrect(ctx, W / 2 - pw / 2, 120, pw, 70, 35); fill_stroke(ctx, RED, 6)
        text_c(ctx, "INGREDIENTES", W / 2, 170, 40, (1, 1, 1))
        np_ = narr_progress("ingr", t)
        for i, (k, label) in enumerate(ING):
            ti = 0.04 + i / len(ING) * 0.9
            q = back_out(clamp((np_ - ti) / 0.05)) if t > n0 else 0
            if q <= 0: continue
            y = 280 + i * 118
            if ti <= np_ < ti + 0.9 / len(ING):
                ctx.set_source_rgba(*hexc('ffd84d'), 0.6); rrect(ctx, 90, y - 62, W - 180, 104, 22); ctx.fill()
            cutout(ctx, f"cut_{k}.png", 175, y - 12, 120 * q)
            font(ctx, 44); ctx.set_source_rgba(*INK, clamp(q)); ctx.move_to(270, y + 4); ctx.show_text(label)
        ctx.restore()
    elif t < z0 - 0.1:
        person(ctx, "juninho", t, j0 - 0.1); flash(ctx, t, j0 - 0.1)
    else:
        person(ctx, "zeze", t, z0 - 0.1, punch=True); flash(ctx, t, z0 - 0.1)
        q = back_out(clamp((t - z0) / 0.25))
        ctx.save(); ctx.translate(W / 2, 330); ctx.scale(q, q); ctx.rotate(-0.08)
        text_c(ctx, "JUNINHO!!", 0, 0, 140, RED, outline=(1, 1, 1), ow=26); ctx.restore()
    draw_dialogue(ctx, "ingr", t)

def bowl_scene(ctx, t, step, text):
    cover(ctx, "tigela.png", 1.0 + 0.008 * t)
    header(ctx, t, step, text)

def s_p1(ctx, t, T):
    n0, nd, ne = Ln("p1", 0); j0, jd, je = Ln("p1", 1); z0 = Ln("p1", 2)[0]
    faint = je + 0.05
    if t < j0 - 0.1:
        bowl_scene(ctx, t, "PASSO 1", "Frango, cenoura, maçã, milho e uva-passa na tigela")
        pr = step_items(narr_progress("p1", t), 5)
        landed = [n for n, p in zip(SALAD_ORDER, pr) if p >= 1]
        salad(ctx, t, landed)
        for n, p in zip(SALAD_ORDER, pr):
            x, y, w = SPOTS[n]; drop_in(ctx, n, p, (x, y), w)
        glass_front(ctx)
        labels = ["2 PEITOS DE FRANGO", "2 CENOURAS", "1 MAÇÃ PICADA", "1 LATA DE MILHO", "½ XÍCARA DE PASSAS"]
        cur = max([i for i, p in enumerate(pr) if p > 0], default=-1)
        if cur >= 0: counter(ctx, cur + 1, 5, labels[cur], (t - n0) * 2, y=560)
    elif t < z0 - 0.1:
        # Juninho fala e DESMAIA: a foto tomba de lado
        f = ease_in_out((t - faint) / 0.45) if t > faint else 0
        ctx.set_source_rgb(0.1, 0.1, 0.12); ctx.paint()
        ctx.save(); ctx.translate(W / 2, H); ctx.rotate(-1.4 * f); ctx.translate(-W / 2, -H)
        person(ctx, "juninho", t, j0 - 0.1); ctx.restore()
        flash(ctx, t, j0 - 0.1)
        if t > faint + 0.4:
            for k in range(3):
                a = t * 4 + k * 2.09
                star(ctx, 300 + 120 * math.cos(a), 1250 + 40 * math.sin(a), 30)
    else:
        person(ctx, "zeze", t, z0 - 0.1); flash(ctx, t, z0 - 0.1)
    draw_dialogue(ctx, "p1", t)

def s_p2(ctx, t, T):
    n0, nd, ne = Ln("p2", 0); z0 = Ln("p2", 1)[0]; j0 = Ln("p2", 2)[0]
    if t < z0 - 0.1:
        bowl_scene(ctx, t, "PASSO 2", "1 xícara de maionese e misture bem")
        np_ = narr_progress("p2", t)
        mayo = clamp((np_ - 0.05) / 0.35); mixp = clamp((np_ - 0.45) / 0.5)
        if t > ne: mixp = 1
        salad(ctx, t, SALAD_ORDER, mixed=mixp, spin=t * 2.2 if 0 < mixp else 0)
        if mayo >= 1 and mixp < 0.6:
            ctx.save(); bowl_clip(ctx); cutout(ctx, "cut_maionese.png", 560, 1200, 330, alpha=1 - mixp / 0.6); ctx.restore()
        drop_in(ctx, "maionese", mayo, (560, 1200), 330)
        if 0 < mixp < 1 or (t > ne and t < z0):   # colher de pau mexendo
            a = t * 7
            ctx.save(); ctx.translate(BOWL["cx"] + 150 * math.cos(a), 1180 + 40 * math.sin(a)); ctx.rotate(0.5 + 0.2 * math.sin(a))
            rrect(ctx, -14, -520, 28, 460, 14); fill_stroke(ctx, hexc('c08a52'), 5)
            ellipse(ctx, 0, -40, 46, 70); fill_stroke(ctx, hexc('c08a52'), 5); ctx.restore()
        glass_front(ctx)
        if 0 < mayo and mixp < 0.3: counter(ctx, 1, 1, "XÍCARA DE MAIONESE", (t - n0) * 2, y=560)
        elif mixp > 0: counter(ctx, 1, 0, "MISTURA COM CARINHO!", (t - n0 - nd * 0.45) * 2, y=560)
    elif t < j0 - 0.1:
        person(ctx, "zeze", t, z0 - 0.1); flash(ctx, t, z0 - 0.1)
    else:
        person(ctx, "juninho", t, j0 - 0.1); flash(ctx, t, j0 - 0.1)
    draw_dialogue(ctx, "p2", t)

def s_p3(ctx, t, T):
    n0, nd, ne = Ln("p3", 0); j0 = Ln("p3", 1)[0]
    if t < j0 - 0.1:
        bowl_scene(ctx, t, "PASSO 3", "Sal, salsinha e 1 hora na geladeira")
        np_ = narr_progress("p3", t)
        salad(ctx, t, SALAD_ORDER, mixed=1, spin=0.4)
        salt = clamp((np_ - 0.02) / 0.3); sals = clamp((np_ - 0.3) / 0.25); fridge = clamp((np_ - 0.6) / 0.35)
        if 0 < salt < 1:
            rnd = random.Random(int(t * 20))
            for _ in range(40):
                ctx.set_source_rgba(1, 1, 1, 0.95); ctx.arc(560 + rnd.uniform(-160, 160), 700 + rnd.uniform(0, 450), 4, 0, 2 * math.pi); ctx.fill()
        if sals >= 1:
            ctx.save(); bowl_clip(ctx); cutout(ctx, "cut_salsinha.png", 560, 1190, 300); ctx.restore()
        drop_in(ctx, "salsinha", sals, (560, 1190), 300)
        glass_front(ctx)
        if fridge > 0:   # relógio acelerado: 1 hora na geladeira
            ctx.set_source_rgba(0.85, 0.93, 1, 0.55 * clamp(fridge * 3)); ctx.paint()
            q = back_out(clamp(fridge * 4))
            ctx.save(); ctx.translate(W / 2, 1000); ctx.scale(q, q)
            ctx.arc(0, 0, 170, 0, 2 * math.pi); fill_stroke(ctx, (1, 1, 1), 10)
            for k in range(12):
                a = k / 12 * 2 * math.pi
                ctx.move_to(140 * math.cos(a), 140 * math.sin(a)); ctx.line_to(158 * math.cos(a), 158 * math.sin(a))
            ctx.set_line_width(8); ctx.set_source_rgb(*INK); ctx.stroke()
            for L, sp, wd in ((110, 1, 12), (70, 1 / 12, 16)):
                a = -math.pi / 2 + fridge * 2 * math.pi * 12 * sp
                ctx.move_to(0, 0); ctx.line_to(L * math.cos(a), L * math.sin(a)); ctx.set_line_width(wd); ctx.stroke()
            ctx.restore()
            text_c(ctx, "1 HORA NA GELADEIRA", W / 2, 1290, 66, BLUE, outline=(1, 1, 1), ow=16)
        elif salt > 0:
            counter(ctx, 1, 0, "SAL E SALSINHA", (t - n0) * 2, y=560)
    else:
        person(ctx, "juninho", t, j0 - 0.1, punch=True); flash(ctx, t, j0 - 0.1)
    draw_dialogue(ctx, "p3", t)

def s_end(ctx, t, T):
    n0, nd, ne = Ln("end", 0); z0, zd, ze = Ln("end", 1); j0 = Ln("end", 2)[0]
    ready = n0 + nd * 0.6
    if t < ready:
        bowl_scene(ctx, t, "PRA SERVIR", "Cubra com batata palha")
        bp = clamp((narr_progress("end", t) - 0.1) / 0.4)
        salad(ctx, t, SALAD_ORDER, mixed=1, spin=0.4)
        ctx.save(); bowl_clip(ctx); cutout(ctx, "cut_salsinha.png", 560, 1190, 300)
        if bp >= 1: cutout(ctx, "cut_batata.png", 560, 1130, 520)
        ctx.restore()
        drop_in(ctx, "batata", bp, (560, 1130), 520)
        glass_front(ctx, 0.2)
        if bp > 0: counter(ctx, 1, 0, "BATATA PALHA POR CIMA", (t - n0) * 2, y=560)
    elif t < z0 - 0.1:
        u = t - ready
        cover(ctx, "pronto.png", 1.12 - 0.04 * clamp(u / 4), 0.5, 0.45); flash(ctx, t, ready, 0.25)
        title_tag(ctx, u, "RECEITA PRONTA!", 280, 110)
        q = back_out(clamp((u - 0.4) / 0.4))
        ctx.save(); ctx.translate(W / 2, 400); ctx.scale(q, q)
        text_c(ctx, "Salpicão para sua festa", 0, 0, 64, GREEN, outline=(1, 1, 1), ow=18); ctx.restore()
        for i in range(8):
            a = 0.5 + 0.5 * math.sin(t * 6 + i * 1.3); ang = i / 8 * 2 * math.pi
            sparkle(ctx, 540 + 420 * math.cos(ang), 1150 + 380 * math.sin(ang), 26 * a + 8, a)
    elif t < j0 - 0.1:
        clip_frame(ctx, "fr_z5", t, z0, 107); vignette(ctx, 0.2); flash(ctx, t, z0 - 0.1)
        title_tag(ctx, t - z0, "SALPICÃO DA TIA ZEZÉ", 250, 70)
    else:
        person(ctx, "juninho", t, j0 - 0.1); flash(ctx, t, j0 - 0.1)
        q = back_out(clamp((t - j0 - 1.5) / 0.4))
        if q > 0:
            ctx.save(); ctx.translate(W / 2, 330); ctx.scale(q, q)
            text_c(ctx, "SEGUE O CANAL!", 0, 0, 96, RED, outline=(1, 1, 1), ow=22); ctx.restore()
    draw_dialogue(ctx, "end", t)

SCENE_FUNCS = {"intro": s_intro, "ingr": s_ingr, "p1": s_p1, "p2": s_p2, "p3": s_p3, "end": s_end}

def sfx_events(Ln, starts, T):
    ev = [dict(sfx="pop", t=max(0, starts[n] - 0.12), gain=0.5) for n in ORDER[1:]]
    # pops a cada linha da lista
    n0, nd, _ = Ln("ingr", 0)
    ev += [dict(sfx="pop", t=n0 + nd * (0.04 + i / 8 * 0.9), gain=0.3) for i in range(8)]
    ev.append(dict(sfx="trip", t=Ln("ingr", 2)[0] + 0.15, gain=0.5, kind="peak"))
    # passo 1: cada ingrediente cai na tigela
    n0, nd, _ = Ln("p1", 0)
    for i in range(5):
        s = 0.08 + 0.84 * i / 5; e = s + 0.84 / 5 * 0.8
        ev.append(dict(sfx="plop", t=n0 + nd * e, gain=0.6, kind="peak"))
    ev.append(dict(sfx="faint", t=Ln("p1", 1)[2] + 0.5, gain=0.7, kind="peak"))
    n0, nd, _ = Ln("p2", 0)
    ev.append(dict(sfx="plop", t=n0 + nd * 0.4, gain=0.8, kind="peak"))
    n0, nd, _ = Ln("p3", 0)
    ev.append(dict(sfx="plop", t=n0 + nd * 0.55, gain=0.5, kind="peak"))
    ev.append(dict(sfx="sparkle", t=n0 + nd * 0.6, gain=0.5))
    ev.append(dict(sfx="trip", t=Ln("p3", 1)[0] + 0.1, gain=0.4, kind="peak"))
    n0, nd, _ = Ln("end", 0)
    ev.append(dict(sfx="crack", t=n0 + nd * 0.5, gain=0.5, kind="peak"))
    ev.append(dict(sfx="sparkle", t=n0 + nd * 0.6, gain=0.7))
    return ev
