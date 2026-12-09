"""EPISÓDIO 3D (Turma dos Ingredientes, versão 3D): Batata-doce rústica na airfryer.
Personagens e objetos são renders 3D (assets/cast3d) animados como bonecos de recorte: pulam, balançam,
esticam/achatam, tremem, e trocam a boca (sprite *_fala.png) sincronizada com a voz.
Legenda grande embaixo com o nome de quem fala; receita escrita em cada passo; prato REAL no final e
cartão com a receita completa."""

import math, random, os
CAST = os.environ.get("CAST3D") or "/home/claude/turma-dos-ingredientes-videos/kit/turma-dos-ingredientes/assets/cast3d"

TITLE = "Batata-doce rústica na airfryer"
TOP_BANNER = "BATATA-DOCE CROCANTE SEM FRITAR!"
ORDER = ["intro", "ingr", "cut", "season", "air", "end", "receita"]
PAD = 0.7
SCRIPT = {
    "intro": [("ovinho", "Hoje tem receita de MAROMBEIRO na airfryer!", 0.9),
              ("batata", "Fala, galera! Batata-doce na área! Carboidrato do BEM!", 0.4),
              ("canela", "Credo, já chegou suado! Quer uma toalhinha, meu bem?", 0.35),
              ("batata", "Isso não é suor, é BRILHO de academia!", 0.35),
              ("cenoura", "Brilho aqui é comigo, querido.", 0.35),
              ("ovinho", "Lá vem briga de vaidade DE NOVO!", 0.35)],
    "ingr":  [("narr", "Você vai precisar de: duas batatas-doces médias, uma colher de sopa de azeite, sal, páprica defumada e um raminho de alecrim.", 0.6),
              ("brocolis", "Alecrim? Aquele primo cheiroso que também se acha árvore?", 0.35),
              ("canela", "Pois é, tem árvore demais nessa família.", 0.35)],
    "cut":   [("narr", "Lave bem as batatas e corte em gomos, com casca e tudo.", 0.6),
              ("batata", "Gomos?! Finalmente vou ter TANQUINHO!", 0.35),
              ("ovinho", "Eu também quero TANQUINHO!", 0.35)],
    "season": [("narr", "Numa tigela, misture os gomos com o azeite, o sal, a páprica e o alecrim.", 0.6),
               ("batata", "Passa o azeite, que hoje eu vou brilhar no palco!", 0.35),
               ("canela", "E uma pitadinha de canela? Não? Tá bom...", 0.5)],
    "air":   [("narr", "Coloque na airfryer preaquecida a duzentos graus, por vinte e cinco minutos, chacoalhando na metade. Não amontoe o cesto!", 0.6),
              ("batata", "Sauna, galera! Queimando... e ficando CROCANTE!", 0.35),
              ("brocolis", "Chacoalha! Todo mundo dançando!", 0.5)],
    "end":   [("batata", "Crocante por fora, macia por dentro... igualzinho a mim!", 1.4),
              ("cenoura", "Tá bom, tá bom... hoje a estrela é você.", 0.35)],
    "receita": [("ovinho", "Segue o canal, que sempre temos receitas novas!", 3.2)],
}
NAMES = {"ovinho": "OVINHO", "canela": "DONA CANELA", "narr": "DONA CANELA", "batata": "BATATA-DOCE",
         "cenoura": "DONA CENOURA", "brocolis": "BRÓCOLIS"}
NAME_COL = {"ovinho": hexc('f2b43c'), "canela": hexc('d0587e'), "narr": hexc('2f8f5b'), "batata": hexc('a4455a'),
            "cenoura": hexc('f28a1e'), "brocolis": hexc('4a9a3a')} if "hexc" in globals() else {}
HEIGHT = {"ovinho": 400, "canela": 500, "cenoura": 490, "brocolis": 380, "batata": 430}
COUNTER = 1345
if "hexc" in globals():
    ORANGE = hexc('f28a1e')
    def whisk(ctx, x, y, t):
        ctx.save(); ctx.translate(x + 30 * math.sin(t * 14), y); ctx.rotate(0.3 * math.sin(t * 14))
        ctx.set_source_rgb(*hexc('8a8a8a')); ctx.set_line_width(10); ctx.move_to(0, -150); ctx.line_to(0, -60); ctx.stroke()
        ctx.set_line_width(4)
        for k in range(-2, 3):
            ctx.move_to(0, -60); ctx.curve_to(k * 22, -40, k * 26, 20, 0, 30); ctx.stroke()
        ctx.restore()          # linha do tampo do balcão (pés e objetos apoiam aqui)

INGR = ["2 batatas-doces médias", "1 colher (sopa) de azeite", "Sal a gosto", "Páprica defumada a gosto", "1 raminho de alecrim"]
STEPS = ["Lave as batatas e corte em gomos, com casca.", "Misture os gomos com azeite, sal, páprica e alecrim.",
         "Airfryer preaquecida a 200 °C por 25 min, chacoalhando na metade.", "Não amontoe o cesto. Sirva quentinha!"]

# ---------------------------------------------------------------- imagens
_IMG = {}
def img(name):
    if name not in _IMG:
        p = os.path.join(CAST, name)
        if p.endswith(".jpg"):
            from PIL import Image
            Image.open(p).convert("RGBA").save("/tmp/_" + name + ".png"); p = "/tmp/_" + name + ".png"
        _IMG[name] = cairo.ImageSurface.create_from_png(p)
    return _IMG[name]

def blit(ctx, name, cx, by, h, rot=0.0, sx=1.0, sy=1.0, alpha=1.0, flip=False, anchor_y=1.0):
    """desenha a imagem com a base (by) e centro x (cx), altura h"""
    s = img(name); k = h / s.get_height()
    ctx.save(); ctx.translate(cx, by); ctx.rotate(rot); ctx.scale(k * sx * (-1 if flip else 1), k * sy)
    ctx.translate(-s.get_width() / 2, -s.get_height() * anchor_y)
    ctx.set_source_surface(s, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(alpha); ctx.restore()

def toon(ctx, who, x, t, scene=None, talk=None, jump=0.0, rot=0.0, shake=0.0, flip=False, scale=1.0, y=None,
         squash=0.0, alpha=1.0, sweat=False, shine=0.0):
    """personagem 3D: respira, pula (estica no ar / achata na queda), fala trocando a boca"""
    by = COUNTER if y is None else y
    talking = speaking(scene, t, who) if (talk is None and scene) else bool(talk)
    tk = talk_amt(t, talking)
    h = HEIGHT[who] * scale
    breathe = 0.012 * math.sin(t * 3.1 + len(who))
    st = 0.04 * tk + breathe + squash
    x2 = x + math.sin(t * 55) * 7 * shake
    sw = 1 - st * 0.6
    rot2 = rot + 0.035 * math.sin(t * 2.3 + len(who)) + (0.05 * math.sin(t * 9) if talking else 0)
    # sombra de contato
    ctx.save(); ctx.translate(x, by + 4); ctx.scale(1, 0.22)
    r = h * 0.36 * (1 - min(jump, 300) / 700)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, r); g.add_color_stop_rgba(0, 0, 0, 0, 0.35 * alpha); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.fill(); ctx.restore()
    name = f"{who}_fala.png" if tk > 0.45 else f"{who}.png"
    blit(ctx, name, x2, by - jump, h, rot2, sw, 1 + st, alpha, flip)
    if sweat:
        for k in range(3):
            ph = (t * 1.6 + k / 3) % 1
            ctx.set_source_rgba(*hexc('7fd3ff'), 0.9 * (1 - ph))
            ellipse(ctx, x2 + (k - 1) * h * 0.18, by - jump - h * (0.8 - ph * 0.3), 9, 14); ctx.fill()
    if shine > 0:
        for k in range(4):
            a = 0.5 + 0.5 * math.sin(t * 7 + k * 1.7)
            sparkle(ctx, x2 - h * 0.3 + k * h * 0.2, by - jump - h * (0.25 + 0.5 * (k % 2)), 22 * a * shine + 6, a * shine, (1, 1, 1))

def hopj(t, f=6.0, a=40):
    return abs(math.sin(t * f)) * a

# ---------------------------------------------------------------- fundo e textos
def draw_bg(ctx, t):
    s = img("cozinha.jpg"); k = 1.04 + 0.01 * math.sin(t * 0.3)
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(k, k); ctx.translate(-W / 2, -H / 2)
    ctx.set_source_surface(s, 0, 0); ctx.paint(); ctx.restore()
    # vinheta suave
    g = cairo.RadialGradient(W / 2, H * 0.45, 300, W / 2, H * 0.45, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.35)
    ctx.set_source(g); ctx.paint()

def wrapc(ctx, text, maxw):
    out, cur = [], ""
    for w in text.split():
        tt = (cur + " " + w).strip()
        if ctx.text_extents(tt).x_advance > maxw and cur: out.append(cur); cur = w
        else: cur = tt
    return out + [cur]

def subtitle(ctx, scene, t):
    """legenda grande embaixo, com o nome de quem fala (todas as falas, inteiras)"""
    for l in TIM[scene]["lines"]:
        if l["start"] - 0.05 <= t <= l["start"] + l["dur"] + 0.25:
            who = l["who"]; p = clamp((t - l["start"]) / 0.18)
            size = 50 if who != "narr" else 44
            font(ctx, size); lines = wrapc(ctx, l["text"], 940)
            lh = size * 1.22; top = 1480
            ctx.save(); ctx.translate(W / 2, top); q = back_out(clamp(p)); ctx.scale(q, q); ctx.translate(-W / 2, -top)
            bw = max(ctx.text_extents(s).x_advance for s in lines) + 70
            bh = lh * len(lines) + 46
            rrect(ctx, W / 2 - bw / 2, top, bw, bh, 30); ctx.set_source_rgba(0.08, 0.05, 0.03, 0.72); ctx.fill()
            nm = NAMES.get(who, who.upper()); font(ctx, 32); nw = ctx.text_extents(nm).x_advance + 40
            rrect(ctx, W / 2 - nw / 2, top - 30, nw, 52, 26); fill_stroke(ctx, NAME_COL.get(who, GOLD), 4)
            text_c(ctx, nm, W / 2, top + 7, 32, (1, 1, 1))
            for i, s in enumerate(lines):
                text_c(ctx, s, W / 2, top + 42 + lh * 0.8 + i * lh, size, (1, 1, 1), outline=(0.08, 0.05, 0.03), ow=8)
            ctx.restore()

def step_card(ctx, t, step, text, y=200):
    """receita escrita: chip do passo + texto completo"""
    p = ease_out(clamp(t / 0.45))
    ctx.save(); ctx.translate(0, (1 - p) * -300)
    font(ctx, 46); lines = wrapc(ctx, text, 860); lh = 58
    bh = lh * len(lines) + 70
    rrect(ctx, 70, y, W - 140, bh, 32); ctx.set_source_rgba(1, 1, 1, 0.94); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    font(ctx, 36); cw = ctx.text_extents(step).x_advance + 50
    rrect(ctx, W / 2 - cw / 2, y - 30, cw, 58, 29); fill_stroke(ctx, GREEN, 5)
    text_c(ctx, step, W / 2, y + 12, 36, (1, 1, 1))
    for i, s in enumerate(lines): text_c(ctx, s, W / 2, y + 66 + i * lh, 46, INK)
    ctx.restore()
    return y + bh

def pop_badge(ctx, x, y, text, p, col):
    if p <= 0: return
    q = back_out(clamp(p / 0.3)); a = clamp(2.2 - p) if p > 1.2 else 1
    ctx.save(); ctx.translate(x, y); ctx.scale(q, q); ctx.rotate(-0.06)
    font(ctx, 54); w = ctx.text_extents(text).x_advance + 56
    rrect(ctx, -w / 2, -48, w, 84, 40); ctx.set_source_rgba(*col, a); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()
    text_c(ctx, text, 0, 12, 54, INK); ctx.restore()

def confetti(ctx, t, t0, n=60, seed=5):
    if t < t0: return
    rnd = random.Random(seed)
    for i in range(n):
        x0 = rnd.uniform(0, W); sp = rnd.uniform(300, 650); ph = rnd.uniform(0, 6)
        y = -40 + (t - t0) * sp - rnd.uniform(0, 400)
        if y < -40 or y > H: continue
        ctx.save(); ctx.translate(x0 + 40 * math.sin(t * 3 + ph), y); ctx.rotate(t * 4 + ph)
        ctx.set_source_rgb(*[hexc('ff5d8f'), hexc('ffd84d'), hexc('39d0ff'), hexc('7be07b'), hexc('b18cff')][i % 5])
        ctx.rectangle(-9, -5, 18, 10); ctx.fill(); ctx.restore()

# ================================================================ cenas
def s_intro(ctx, t, T):
    draw_bg(ctx, t)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 330); ctx.scale(p, p); ctx.rotate(-0.04 + 0.02 * math.sin(t * 2))
    text_c(ctx, "BATATA-DOCE", 0, 0, 118, hexc('a4455a'), outline=(1, 1, 1), ow=24)
    text_c(ctx, "RÚSTICA", 0, 112, 108, ORANGE, outline=(1, 1, 1), ow=22)
    text_c(ctx, "NA AIRFRYER", 0, 205, 80, GREEN, outline=(1, 1, 1), ow=20)
    ctx.restore()
    L = [Ln("intro", i) for i in range(6)]
    fight = t > L[4][0] - 0.1
    # Ovinho chega pulando
    ox = lerp(-200, 170, ease_out(clamp(t / 0.7)))
    toon(ctx, "ovinho", ox, t, "intro", jump=hopj(t, 7, 70) if t < L[0][2] else (hopj(t, 14, 15) if fight else 0),
         shake=1 if t > L[5][0] else 0, sweat=fight, rot=-0.15 if t > L[5][0] else 0)
    # Batata entra fazendo polichinelo
    bp = ease_out(clamp((t - (L[1][0] - 0.7)) / 0.7))
    if bp > 0:
        bx = lerp(1350, 520, bp) - (60 * ease_out(clamp((t - L[4][0] + 0.4) / 0.5)) if fight else 0)
        jacks = L[1][0] - 0.7 < t < L[1][2]
        toon(ctx, "batata", bx, t, "intro", jump=hopj(t, 9, 80) if jacks else hopj(t, 4, 12),
             squash=-0.06 * abs(math.sin(t * 9)) if jacks else 0, shine=1 if t > L[3][0] - 0.2 else 0.3,
             sweat=L[2][0] < t < L[3][2], shake=0.6 if fight else 0)
    # Canela, diva, oferece a toalhinha
    cp = ease_out(clamp((t - (L[2][0] - 0.6)) / 0.6))
    if cp > 0:
        toon(ctx, "canela", lerp(W + 220, 900, cp), t, "intro", rot=0.08 if L[2][0] < t < L[2][2] else 0,
             shake=0.7 if fight else 0, jump=hopj(t, 5, 15) if fight else 0)
        if L[2][0] < t < L[3][0] + 0.8:   # toalhinha voando até a batata
            k = ease_in_out(clamp((t - L[2][0] - 0.8) / 0.8))
            tx, ty = lerp(860, 600, k), lerp(1000, 1000 - 80 * math.sin(k * math.pi), k)
            ctx.save(); ctx.translate(tx, ty); ctx.rotate(0.4 * math.sin(t * 10))
            rrect(ctx, -55, -35, 110, 70, 12); fill_stroke(ctx, (1, 1, 1), 5)
            ctx.set_source_rgba(*hexc('39d0ff'), 0.8); ctx.rectangle(-55, 20, 110, 10); ctx.fill(); ctx.restore()
    # Cenoura desce do céu com brilho
    ep = ease_out(clamp((t - (L[4][0] - 0.6)) / 0.6))
    if ep > 0:
        for k in range(6):
            a = t * 3 + k
            if t < L[4][2] + 0.3: sparkle(ctx, 720 + 120 * math.cos(a), 1050 + 120 * math.sin(a), 20, 0.85)
        toon(ctx, "cenoura", 700, t, "intro", y=COUNTER - (1 - ep) * 900, jump=hopj(t, 6, 25) if t > L[4][2] else 0,
             shake=0.7 if t > L[5][0] else 0)
    if fight:   # estrelinhas de briga
        for k in range(6):
            ph = (t * 3 + k * 0.17) % 1
            star(ctx, 610 - 50 * ph + k * 8, 860 - 70 * math.sin(ph * math.pi), 16 * (1 - ph) + 5)
        pop_badge(ctx, 540, 640, "BRIGA DE VAIDADE!", (t - L[5][0]) * 1.5, hexc('ffd84d'))
    subtitle(ctx, "intro", t)

def s_ingr(ctx, t, T):
    draw_bg(ctx, t)
    n0, nd, ne = Ln("ingr", 0); s1, d1, e1 = Ln("ingr", 1); s2, d2, e2 = Ln("ingr", 2)
    np_ = narr_progress("ingr", t)
    p = ease_out(clamp(t / 0.45))
    ctx.save(); ctx.translate(0, (1 - p) * -900)
    rrect(ctx, 60, 200, W - 120, 640, 40); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    font(ctx, 42); pw = ctx.text_extents("INGREDIENTES").x_advance + 70
    rrect(ctx, W / 2 - pw / 2, 168, pw, 70, 35); fill_stroke(ctx, RED, 6)
    text_c(ctx, "INGREDIENTES", W / 2, 218, 42, (1, 1, 1))
    for i, item in enumerate(INGR):
        ti = i / len(INGR) * 0.9
        q = back_out(clamp((np_ - ti) / 0.05)) if t > n0 else 0
        if t > ne: q = 1
        if q <= 0: continue
        y = 330 + i * 108
        if t < ne and ti <= np_ < ti + 0.9 / len(INGR):
            ctx.set_source_rgba(*hexc('ffd84d'), 0.65); rrect(ctx, 95, y - 60, W - 190, 84, 22); ctx.fill()
        ctx.save(); ctx.translate(140, y - 18); ctx.scale(q, q)
        ctx.new_path(); ctx.arc(0, 0, 27, 0, 2 * math.pi); fill_stroke(ctx, GOLD, 5)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.move_to(-12, 0); ctx.line_to(-3, 10); ctx.line_to(14, -10); ctx.stroke()
        ctx.restore()
        font(ctx, 48); ctx.set_source_rgba(*INK, clamp(q)); ctx.move_to(190, y); ctx.show_text(item)
    ctx.restore()
    toon(ctx, "brocolis", 190, t, "ingr", jump=hopj(t, 8, 45) if s1 < t < e1 else 0, rot=0.1 if s1 < t < e1 else 0)
    toon(ctx, "batata", 520, t, "ingr", jump=hopj(t, 4, 15), shine=0.5)
    toon(ctx, "canela", 880, t, "ingr", rot=-0.08 if t > s2 else 0, jump=hopj(t, 5, 10) if t > e2 else 0)
    if t > s2 + 0.4:   # risada geral
        pop_badge(ctx, 540, 930, "KKKKK", (t - s2 - 0.4) * 1.5, hexc('ffd84d'))
    subtitle(ctx, "ingr", t)

def s_cut(ctx, t, T):
    draw_bg(ctx, t)
    n0, nd, ne = Ln("cut", 0); s1, d1, e1 = Ln("cut", 1); s2, d2, e2 = Ln("cut", 2)
    step_card(ctx, t, "PASSO 1", STEPS[0])
    np_ = narr_progress("cut", t)
    chop = clamp((np_ - 0.35) / 0.6) if t < ne else 1
    # tábua 3D no balcão + faca cortando
    blit(ctx, "tabua.png", 470, COUNTER + 10, 260, 0.0)
    if 0 < chop < 1:
        ph = (t * 3.2) % 1
        ctx.save(); ctx.translate(500 + 80 * math.sin(t * 1.3), 1130 + 70 * math.sin(ph * math.pi)); ctx.scale(0.9, 0.9)
        knife(ctx, 0, 0, 0.0); ctx.restore()
        if ph < 0.15:
            for k in range(5):
                sparkle(ctx, 470 + k * 30 - 60, 1200 - k * 12, 10, 0.8, hexc('f59a3a'))
    if chop > 0: counter(ctx, max(1, int(chop * 8)), 8, "GOMOS", (t - n0 - nd * 0.35) * 2, y=760)
    if np_ < 0.35 and t > n0:   # gotas de água: lavando
        for k in range(12):
            ph = (t * 2 + k / 12) % 1
            ctx.arc(380 + k * 16, 1000 + ph * 200, 7, 0, 2 * math.pi); ctx.set_source_rgba(*hexc('5ab8ff'), 0.8 * (1 - ph)); ctx.fill()
        counter(ctx, 1, 0, "LAVE BEM", (t - n0) * 2, y=760)
    toon(ctx, "canela", 140, t, "cut", scale=0.92, rot=0.05)
    proud = t > s1
    toon(ctx, "batata", 810, t, "cut", jump=hopj(t, 9, 80) if s1 < t < e1 else hopj(t, 4, 10),
         shake=1 if s1 < t < s1 + 0.5 else 0, shine=1 if proud else 0, squash=-0.05 if proud else 0)
    if proud: pop_badge(ctx, 810, 820, "TANQUINHO!", (t - s1 - 0.3) * 1.5, hexc('7be07b'))
    oq = ease_out(clamp((t - s2 + 0.5) / 0.4))
    if oq > 0:   # Ovinho entra correndo querendo tanquinho também
        toon(ctx, "ovinho", lerp(-200, 330, oq), t, "cut", y=COUNTER + 40, scale=0.75, jump=hopj(t, 10, 70), rot=0.1 * math.sin(t * 10))
        if t > e2: pop_badge(ctx, 330, 1080, "DE CANETA!", (t - e2) * 2, hexc('ffd84d'))
    subtitle(ctx, "cut", t)

def s_season(ctx, t, T):
    draw_bg(ctx, t)
    n0, nd, ne = Ln("season", 0); s1, d1, e1 = Ln("season", 1); s2, d2, e2 = Ln("season", 2)
    step_card(ctx, t, "PASSO 2", STEPS[1])
    np_ = narr_progress("season", t)
    items = [clamp((np_ - (0.2 + k * 0.17)) / 0.15) for k in range(4)]
    stir = t > ne - 0.3
    wob = 0.04 * math.sin(t * 14) if stir else 0
    blit(ctx, "tigela.png", 520, COUNTER + 15, 300, wob)
    lab = ["1 COLHER DE AZEITE", "SAL", "PÁPRICA DEFUMADA", "ALECRIM"]
    cur = max([k for k in range(4) if items[k] > 0] or [-1])
    if cur >= 0 and t < s1:
        counter(ctx, 1, 0, lab[cur], (t - n0 - nd * (0.2 + cur * 0.17)) * 2, y=760)
        col = [hexc('d8c84a'), (1, 1, 1), hexc('b8321e'), hexc('3b7d2e')][cur]
        for k in range(18):   # chuva do tempero caindo na tigela
            ph = (t * 1.8 + k / 18) % 1
            ctx.arc(470 + (k * 37) % 110, 880 + ph * 230, 6 if cur != 3 else 4, 0, 2 * math.pi)
            ctx.set_source_rgba(*col, 1 - ph); ctx.fill()
    if stir:
        whisk(ctx, 520, 1120, t)
    spot = s1 - 0.2 < t < e1 + 0.3
    if spot:   # holofote de palco
        g = cairo.RadialGradient(820, 1100, 20, 820, 1100, 380); g.add_color_stop_rgba(0, 1, 1, 0.8, 0.45); g.add_color_stop_rgba(1, 1, 1, 0.8, 0)
        ctx.set_source(g); ctx.paint()
    toon(ctx, "batata", 830, t, "season", jump=hopj(t, 6, 45) if spot else 8, shine=1 if spot else 0.5,
         rot=0.12 * math.sin(t * 6) if spot else 0)
    hope = s2 - 0.2 < t < s2 + d2 * 0.55
    sad = t > s2 + d2 * 0.55
    cx = 180 + (130 * ease_out(clamp((t - s2 + 0.2) / 0.5)) if hope else 0)
    toon(ctx, "canela", cx, t, "season", shake=1 if hope else 0, jump=hopj(t, 8, 30) if hope else 0,
         rot=-0.15 if sad and t < e2 + 0.3 else 0, scale=0.95)
    if sad:
        pop_badge(ctx, 830, 850, "NÃO!", (t - s2 - d2 * 0.55) * 3, hexc('ff8f8f'))
        pop_badge(ctx, 520, 800, "NÃO!", (t - s2 - d2 * 0.55) * 3 - 0.2, hexc('ff8f8f'))
    subtitle(ctx, "season", t)

def s_air(ctx, t, T):
    draw_bg(ctx, t)
    n0, nd, ne = Ln("air", 0); s1, d1, e1 = Ln("air", 1); s2, d2, e2 = Ln("air", 2)
    step_card(ctx, t, "PASSO 3", STEPS[2])
    if t < s1: mins = 25.0
    elif t < s2: mins = 25 - 12.5 * clamp((t - s1) / (s2 - s1))
    elif t < e2: mins = 12.5
    else: mins = max(0, 12.5 - 12.5 * clamp((t - e2) / max(0.5, T - e2 - 0.6)))
    shaking = s2 - 0.1 < t < e2 + 0.3
    blit(ctx, "airfryer.png", 520, COUNTER + 10, 400, 0.06 * math.sin(t * 40) if shaking else 0,
         sx=1 + (0.03 * math.sin(t * 30) if shaking else 0))
    # visor com o tempo
    timer = f"{int(mins):02d}:{int((mins % 1) * 60):02d}"
    counter(ctx, 1, 0, f"200 °C  •  {timer}", 1 if t > n0 + nd * 0.2 else 0, y=760)
    if t > n0 + nd * 0.3 and not shaking: steam(ctx, 520, 930, t, 3, 0.45)
    if t > n0 + nd * 0.8 and t < s1 + 1.0: pop_badge(ctx, 520, 880, "NÃO AMONTOE!", (t - n0 - nd * 0.8) * 1.5, hexc('ffd84d'))
    if shaking:
        q = back_out(clamp((t - s2) / 0.3))
        ctx.save(); ctx.translate(540, 880); ctx.scale(q, q); ctx.rotate(math.sin(t * 30) * 0.06)
        text_c(ctx, "CHACOALHA!", 0, 0, 110, RED, outline=(1, 1, 1), ow=20); ctx.restore()
    dance = t > s2 - 0.1
    toon(ctx, "brocolis", 170, t, "air", jump=hopj(t, 9, 60) if dance else 0, shake=0.8 if shaking else 0,
         rot=0.2 * math.sin(t * 8) if dance else 0)
    toon(ctx, "batata", 870, t, "air", jump=hopj(t, 8, 60) if dance else hopj(t, 3, 6), sweat=s1 < t < s2 + 0.5,
         shake=0.8 if shaking else 0, rot=0.2 * math.sin(t * 7 + 1) if dance else 0, scale=0.92)
    if s1 < t < s2: steam(ctx, 870, COUNTER - 420, t, 3, 0.6)
    subtitle(ctx, "air", t)

def s_end(ctx, t, T):
    draw_bg(ctx, t)
    s0, d0, e0 = Ln("end", 0); s1, d1, e1 = Ln("end", 1)
    # PRATO DE VERDADE (foto real)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 560); ctx.scale(p, p); ctx.rotate(-0.025 + 0.01 * math.sin(t * 2))
    s = img("prato_batata.png"); pw, ph = 940, 529; k = pw / s.get_width()
    rrect(ctx, -pw / 2 - 14, -ph / 2 - 14, pw + 28, ph + 28, 30); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.save(); rrect(ctx, -pw / 2, -ph / 2, pw, ph, 22); ctx.clip()
    z = 1 + 0.04 * t / max(T, 1); ctx.scale(k * z, k * z); ctx.translate(-s.get_width() / 2, -s.get_height() / 2)
    ctx.set_source_surface(s, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD); ctx.paint(); ctx.restore()
    ctx.restore()
    q = back_out(clamp((t - 0.3) / 0.5))
    ctx.save(); ctx.translate(W / 2, 255); ctx.scale(q, q); ctx.rotate(-0.04)
    text_c(ctx, "RECEITA PRONTA!", 0, 0, 100, RED, outline=(1, 1, 1), ow=24); ctx.restore()
    q2 = back_out(clamp((t - 0.7) / 0.5))
    ctx.save(); ctx.translate(W / 2, 890); ctx.scale(q2, q2)
    text_c(ctx, "Batata-doce rústica · para sua festa", 0, 0, 50, hexc('a4455a'), outline=(1, 1, 1), ow=14); ctx.restore()
    for i in range(8):
        a = 0.5 + 0.5 * math.sin(t * 6 + i * 1.3); ang = i / 8 * 2 * math.pi
        sparkle(ctx, 540 + 500 * math.cos(ang), 560 + 300 * math.sin(ang), 26 * a + 8, a)
    confetti(ctx, t, 0.2)
    hug = t > s1 - 0.1
    hx = ease_out(clamp((t - s1 + 0.1) / 0.6)) if hug else 0
    toon(ctx, "ovinho", 110, t, "end", jump=hopj(t, 6, 55), scale=0.85)
    toon(ctx, "brocolis", 300, t, "end", jump=hopj(t, 6.5, 50), scale=0.85, rot=0.15 * math.sin(t * 6))
    toon(ctx, "batata", 520 + 30 * hx, t, "end", jump=hopj(t, 5, 30), shine=1, scale=0.9)
    toon(ctx, "cenoura", lerp(780, 700, hx), t, "end", rot=-0.18 * hx, jump=hopj(t, 5, 20), scale=0.85)
    toon(ctx, "canela", 950, t, "end", jump=hopj(t, 5.5, 35), scale=0.85, rot=0.1 * math.sin(t * 5))
    if hug:
        for k in range(6):
            ph = (t * 1.2 + k / 6) % 1
            star(ctx, 620 + math.sin(k * 2 + t) * 90, COUNTER - 450 - ph * 200, 18 * (1 - ph) + 5, hexc('ff7fb6'))
    subtitle(ctx, "end", t)

def s_receita(ctx, t, T):
    # cartão final: receita completa sobre a foto real do prato
    s = img("prato_batata.png"); k = H / s.get_height() * 1.0
    ctx.save(); ctx.translate(W / 2, H / 2); zz = 1.05 + 0.02 * t / max(T, 1); ctx.scale(k * zz, k * zz)
    ctx.translate(-s.get_width() / 2, -s.get_height() / 2); ctx.set_source_surface(s, 0, 0); ctx.paint(); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.paint()
    p = back_out(clamp(t / 0.5))
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(p, p); ctx.translate(-W / 2, -H / 2)
    rrect(ctx, 50, 190, W - 100, 1180, 40); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    y = 230
    def chip(txt, col):
        nonlocal y
        font(ctx, 42); w = ctx.text_extents(txt).x_advance + 60
        rrect(ctx, W / 2 - w / 2, y, w, 66, 33); fill_stroke(ctx, col, 4); text_c(ctx, txt, W / 2, y + 47, 42, (1, 1, 1)); y += 130
    chip("INGREDIENTES", RED)
    for it in INGR:
        ctx.set_source_rgb(*GOLD); ctx.arc(115, y - 14, 14, 0, 2 * math.pi); ctx.fill()
        font(ctx, 44, bold=True); ctx.set_source_rgb(*INK); ctx.move_to(145, y); ctx.show_text(it); y += 66
    y += 24; chip("MODO DE PREPARO", GREEN)
    for i, st in enumerate(STEPS):
        font(ctx, 44); lines = wrapc(ctx, st, 800)
        ctx.set_source_rgb(*GREEN); ctx.arc(118, y - 14, 26, 0, 2 * math.pi); ctx.fill()
        text_c(ctx, str(i + 1), 118, y, 34, (1, 1, 1))
        for kk, l in enumerate(lines):
            font(ctx, 44); ctx.set_source_rgb(*INK); ctx.move_to(165, y + kk * 56); ctx.show_text(l)
        y += 56 * len(lines) + 20
    ctx.restore()
    # Ovinho e Canela acenando embaixo
    toon(ctx, "ovinho", 200, t, "receita", y=1900, scale=0.9, jump=hopj(t, 5, 25))
    toon(ctx, "canela", 900, t, "receita", y=1920, scale=0.8, jump=hopj(t, 5.5, 20))
    subtitle(ctx, "receita", t)
    # selo do canal
    font(ctx, 38); w = ctx.text_extents("@focusanimation1124").x_advance + 50
    rrect(ctx, W / 2 - w / 2, 1400, w, 62, 31); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill()
    text_c(ctx, "@focusanimation1124", W / 2, 1443, 38, (1, 1, 1))

SCENE_FUNCS = {"intro": s_intro, "ingr": s_ingr, "cut": s_cut, "season": s_season, "air": s_air, "end": s_end,
               "receita": s_receita}

def sfx_events(Ln, starts, T):
    ev = [dict(sfx="pop", t=max(0, starts[n] - 0.12), gain=0.5) for n in ORDER[1:]]
    ev.append(dict(sfx="sparkle", t=Ln("intro", 1)[0] - 0.6, gain=0.6))
    ev.append(dict(sfx="sparkle", t=Ln("intro", 4)[0] - 0.5, gain=0.6))
    n0, nd, _ = Ln("ingr", 0)
    ev += [dict(sfx="pop", t=n0 + nd * (i / 5 * 0.9), gain=0.35) for i in range(5)]
    n0, nd, _ = Ln("cut", 0)
    ev.append(dict(sfx="chop", t=n0 + nd * 0.35, gain=0.6, maxlen=nd * 0.6))
    ev.append(dict(sfx="sparkle", t=Ln("cut", 1)[0] + 0.3, gain=0.7))
    n0, nd, _ = Ln("season", 0)
    ev += [dict(sfx="plop", t=n0 + nd * (0.2 + k * 0.17 + 0.1), gain=0.4, kind="peak") for k in range(4)]
    ev.append(dict(sfx="trip", t=Ln("season", 2)[0] + Ln("season", 2)[1] * 0.55, gain=0.4))
    n0, nd, _ = Ln("air", 0)
    ev.append(dict(sfx="sizzle", t=n0 + nd * 0.5, gain=0.15, kind="bed", dur=T["air"] - nd * 0.5 - 0.6))
    ev.append(dict(sfx="trip", t=Ln("air", 2)[0], gain=0.6))
    ev.append(dict(sfx="sparkle", t=starts["end"] + 0.2, gain=0.6))
    ev.append(dict(sfx="sparkle", t=starts["receita"] + 0.1, gain=0.5))
    return ev
