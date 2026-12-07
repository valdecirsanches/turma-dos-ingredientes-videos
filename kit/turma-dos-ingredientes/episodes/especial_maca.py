"""ESPECIAL DA FAMÍLIA (1x por semana): TODO MUNDO junto, inclusive a CHEF LIA (recorte 3D que sai da TV).
Receita leve na airfryer: maçã assada com mel, canela e aveia. Narração da Lia (voz Keren).
A Lia aqui é a versão 2D animada (dolls.py, LIA): boca sincronizada com a voz, braços cozinhando, trança balançando.
Todos atrás/em cima de uma MESA: a Lia atrás, os ingredientes-personagens em cima do tampo.
Áudio da TV: falas/liatv_0.wav ("Oi, docinho! Eu sou a Lia!") e liatv_1.wav ("Com carinho... beijinho!"), tirados de assets/lia/."""

import random, math, os
if "draw_bg" in globals():
    _fr = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodes", "frango_airfryer.py")
    exec(compile(open(_fr, encoding="utf-8").read(), _fr, "exec"), globals())   # traz cenoura, brócolis, airfryer...
    MEDIA = os.environ.get("MEDIA", ".")
    _IMG = {}
    def img(path):
        if path not in _IMG:
            _IMG[path] = cairo.ImageSurface.create_from_png(os.path.join(MEDIA, path)) if os.path.exists(os.path.join(MEDIA, path)) else None
        return _IMG[path]
    NARRATOR = "lia"; CAPTION_NAME = "CHEF LIA"

TITLE = "Maçã assada na airfryer"
TOP_BANNER = "ESPECIAL DA FAMÍLIA: MAÇÃ NA AIRFRYER!"
ORDER = ["intro", "ingr", "cut", "season", "air", "end"]
PAD = 0.6
SCRIPT = {
    "intro": [("liatv", "Oi, docinho! Eu sou a Lia!", 0.8),
              ("ovinho", "A LIA saiu da TV! É o ESPECIAL DA FAMÍLIA!", 1.0),
              ("lia", "Hoje é todo mundo junto na cozinha, docinho!", 0.3),
              ("canela", "Maçã com CANELA? Finalmente, eu e a doçura no mesmo episódio!", 0.3),
              ("ovinho", "E... leva ovo?", 0.3),
              ("lia", "Nenhum ovinho, prometo!", 0.2),
              ("ovinho", "AAAH! Melhor dia da minha VIDA!", 0.2)],
    "ingr":  [("narr", "Você vai precisar de: duas maçãs, uma colher de sopa de mel, canela em pó, duas colheres de sopa de aveia, e iogurte natural para servir.", 0.5),
              ("pao", "Aveia? No meu tempo, sobremesa era PÃO com açúcar!", 0.3),
              ("cenoura", "Seu Pão, o senhor tá desatualizado. Hoje é tudo FIT!", 0.3)],
    "cut":   [("narr", "Corte as maçãs ao meio e tire as sementes com uma colherzinha.", 0.5),
              ("brocolis", "Que corte limpinho! Parece cirurgia de árvore!", 0.3)],
    "season": [("narr", "Regue com o mel, polvilhe bastante canela e cubra com a aveia.", 0.5),
               ("canela", "BASTANTE canela! Ouviram? BASTANTE!", 0.3),
               ("leite", "E o leite condensado? Ninguém me chamou?!", 0.3),
               ("lia", "Hoje não, fofinho... mas você ganha um abraço!", 0.3)],
    "air":   [("narr", "Leve à airfryer preaquecida a cento e oitenta graus, por quinze minutos, até ficarem macias e douradinhas.", 0.5),
              ("ovinho", "Hmm... cheirinho de casa de vó!", 0.3),
              ("cenoura", "Bronzeado perfeito. Aprovado pela estrela!", 0.3)],
    "end":   [("narr", "Sirva com uma colherada de iogurte natural.", 0.6),
              ("lia", "Tcharam! Sobremesa levinha pra família toda!", 0.3),
              ("canela", "Todo mundo junto... até a diva aqui ficou emocionada.", 0.3),
              ("ovinho", "Segue o canal, que sempre temos receitas novas!", 0.3),
              ("liatv", "Com carinho... beijinho!", 0.3)],
}

# ---------------------------------------------------------------- desenhos
def apple(ctx, x, y, s=1.0, t=0.0, face=None, talk=False, seed=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -46); ctx.curve_to(40, -78, 92, -40, 74, 12); ctx.curve_to(62, 60, 20, 78, 0, 62)
    ctx.curve_to(-20, 78, -62, 60, -74, 12); ctx.curve_to(-92, -40, -40, -78, 0, -46); ctx.close_path()
    fill_stroke(ctx, hexc('e0352b'), 6)
    ctx.set_source_rgba(1, 1, 1, 0.35); ellipse(ctx, -36, -20, 14, 22); ctx.fill()
    ctx.set_source_rgb(*hexc('6b3d1f')); ctx.set_line_width(7); ctx.move_to(0, -46); ctx.line_to(6, -72); ctx.stroke()
    ctx.save(); ctx.translate(18, -70); ctx.rotate(-0.4); ellipse(ctx, 0, 0, 22, 10); fill_stroke(ctx, hexc('3faa4f'), 4); ctx.restore()
    if face:
        bl = blink_at(t, seed); eye(ctx, -24, 4, 0.8, bl); eye(ctx, 24, 4, 0.8, bl); mouth(ctx, 0, 30, 0.6, face, talk)
    ctx.restore()

def apple_half(ctx, x, y, s=1.0, seeds=True, honey=0.0, cin=0.0, oats=0.0, baked=0.0, seed=0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 74, 62); fill_stroke(ctx, mix(hexc('e0352b'), hexc('a8331f'), baked), 6)
    ellipse(ctx, 0, -4, 64, 52); ctx.set_source_rgb(*mix(hexc('fff4d6'), hexc('e9b264'), baked)); ctx.fill()
    if seeds:
        ctx.set_source_rgb(*hexc('5a3418'))
        for a in range(5):
            ang = a * 2 * math.pi / 5; ellipse(ctx, math.cos(ang) * 14, -4 + math.sin(ang) * 14, 5, 8); ctx.fill()
    else:
        ellipse(ctx, 0, -4, 20, 16); ctx.set_source_rgb(*mix(hexc('f3e2b8'), hexc('d99a4c'), baked)); ctx.fill()
    if honey > 0:
        ctx.set_source_rgba(*hexc('f5b324'), 0.75 * honey); ellipse(ctx, 0, -4, 50 * honey, 40 * honey); ctx.fill()
    rnd = random.Random(seed)
    for i in range(int(30 * cin)):
        ctx.arc(rnd.uniform(-48, 48), rnd.uniform(-38, 30), 3, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('8a4a1b')); ctx.fill()
    for i in range(int(22 * oats)):
        ctx.save(); ctx.translate(rnd.uniform(-44, 44), rnd.uniform(-34, 26)); ctx.rotate(rnd.uniform(0, 3))
        ellipse(ctx, 0, 0, 7, 4); ctx.set_source_rgb(*mix(hexc('efe2c0'), hexc('c98a3a'), baked)); ctx.fill(); ctx.restore()
    ctx.restore()

def tray(ctx, x, y, w=520):
    rrect(ctx, x - w / 2, y - 30, w, 60, 26); fill_stroke(ctx, hexc('d9a066'), 6)

def honey_jar(ctx, x, y, tilt):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    rrect(ctx, -50, -70, 100, 130, 24); fill_stroke(ctx, hexc('f5b324'), 6)
    rrect(ctx, -40, -92, 80, 26, 8); fill_stroke(ctx, hexc('c98a3a'), 5)
    text_c(ctx, "MEL", 0, 10, 30, INK); ctx.restore()

def oat_bag(ctx, x, y, tilt):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    rrect(ctx, -60, -90, 120, 170, 16); fill_stroke(ctx, hexc('fff3d6'), 6); text_c(ctx, "AVEIA", 0, 10, 28, GREEN); ctx.restore()

def yogurt(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-40, -50); ctx.line_to(40, -50); ctx.line_to(32, 40); ctx.line_to(-32, 40); ctx.close_path(); fill_stroke(ctx, (1, 1, 1), 5)
    text_c(ctx, "IOGURTE", 0, 4, 18, BLUE); ctx.restore()

CONF = [(random.Random(i).uniform(-1, 1), random.Random(i + 99).uniform(-1.4, -0.4), i) for i in range(80)]
def confetti(ctx, t, t0, x=540, y=900, life=3.0):
    if not (t0 <= t < t0 + life): return
    u = t - t0
    cols = [hexc('ff7fb6'), hexc('ffd23f'), hexc('6cd3ff'), hexc('b98cff'), (1, 1, 1), hexc('6be08a')]
    for vx, vy, i in CONF:
        px = x + vx * 800 * u; py = y + vy * 1300 * u + 900 * u * u
        if 0 < py < H:
            ctx.save(); ctx.translate(px, py); ctx.rotate(u * 9 + i); ctx.rectangle(-11, -6, 22, 12)
            c = cols[i % len(cols)]; ctx.set_source_rgba(*c, max(0, 1 - u / life)); ctx.fill(); ctx.restore()

# ---------------------------------------------------------------- palco: MESA
TABLE_Y = 1400
ZOOM = 1.25   # o palco (mesa + personagens) é desenhado ampliado em volta do tampo da mesa
X_OV, X_BR, X_LIA, X_CE, X_CA = 200, 345, 540, 745, 890
LIA_FEET = TABLE_Y + 115; LIA_S = 1.22
BUB_Y = 610
_LATER = []
def later(fn, *a, **k): _LATER.append((fn, a, k))
def stage_begin(ctx):
    ctx.save(); ctx.translate(540, TABLE_Y); ctx.scale(ZOOM, ZOOM); ctx.translate(-540, -TABLE_Y)
def stage_end(ctx):
    ctx.restore()
    while _LATER:
        fn, a, k = _LATER.pop(0); fn(*a, **k)
def SX(x): return 540 + (x - 540) * ZOOM
def SY(y): return TABLE_Y + (y - TABLE_Y) * ZOOM
if "BUB" in globals():
    BUB["ovinho"] = dict(c=(290, BUB_Y), tail=(SX(X_OV), 900), col=(1, 1, 1))
    BUB["canela"] = dict(c=(790, BUB_Y), tail=(SX(X_CA), 870), col=hexc('ffe3f1'))
    GUEST_COL.update({"lia": (1, 0.9, 0.96), "liatv": (1, 0.9, 0.96), "pao": (1, 0.94, 0.83), "leite": (0.89, 0.94, 1)})
_gb = {"lia": ((540, BUB_Y - 30), (600, 720)), "liatv": ((540, BUB_Y - 30), (600, 720)), "brocolis": ((360, BUB_Y), (SX(X_BR), 1060)),
       "cenoura": ((740, BUB_Y), (SX(X_CE), 1000)), "pao": ((360, BUB_Y), (SX(250), 1150)), "leite": ((700, BUB_Y), (SX(640), 1150))}
GUEST_BUB = {s: dict(_gb) for s in ORDER}

def table(ctx, t):
    # tampo de madeira + toalha xadrez rosa
    rrect(ctx, -20, TABLE_Y - 22, W + 40, 64, 18); fill_stroke(ctx, hexc('c98a4e'), 7)
    ctx.rectangle(0, TABLE_Y + 40, W, H - TABLE_Y - 40); ctx.set_source_rgb(*hexc('ffd6e6')); ctx.fill()
    ctx.set_source_rgba(*hexc('ff8fbd'), 0.45)
    for k in range(0, W, 70): ctx.rectangle(k, TABLE_Y + 40, 35, H); ctx.fill()
    for k in range(TABLE_Y + 40, H, 70): ctx.rectangle(0, k, W, 35); ctx.fill()
    for k in range(16):   # babado
        ctx.new_path(); ctx.arc(k * 70 + 35, TABLE_Y + 40, 35, 0, math.pi); ctx.set_source_rgb(*hexc('ff8fbd')); ctx.fill()

def lia_talking(scene, t):
    return speaking(scene, t, "lia") or speaking(scene, t, "liatv")

def lia2d(ctx, scene, t, x=X_LIA, feet=LIA_FEET, s=LIA_S, mood=None, armL="talk", armR="talk", targetL=None, targetR=None,
          jump=0.0, hold=None, lean=0.0):
    tk = lia_talking(scene, t)
    m = mood or ("happy" if tk else "happy")
    if not tk and armL == "talk": armL = "rest"
    if not tk and armR == "talk": armR = "rest"
    return draw_doll(ctx, LIA, x, feet, t, s=s, mood=m, talk=tk, armL=armL, armR=armR, targetL=targetL, targetR=targetR,
                     jump=jump, hold=hold, lean=lean, seed=0.3)

def crew(ctx, t, scene, energy=1.0, ov=None, ca=None, ce=None, br=None):
    """ingredientes em cima da mesa, sempre dançando (alegria total)"""
    e = energy
    def sp(w): return speaking(scene, t, w)
    b = dict(mood='proud' if sp("brocolis") else 'happy', jump=abs(math.sin(t * 5 + 1)) * 28 * e, rot=math.sin(t * 5) * 0.07 * e); b.update(br or {})
    x_br = b.pop("x", X_BR); y_br = b.pop("y", TABLE_Y + 6)
    draw_brocolis(ctx, x_br, y_br, t, 0.5, talk=sp("brocolis"), **b)
    c = dict(jump=abs(math.sin(t * 5 + 2)) * 26 * e, rot=math.sin(t * 5 + 2) * 0.07 * e); c.update(ce or {})
    draw_cenoura(ctx, X_CE, TABLE_Y + 6, t, 0.55, c.pop("mood", 'smug' if sp("cenoura") else 'diva'), talk=sp("cenoura"), **c)
    o = dict(mood='happy', jump=abs(math.sin(t * 5)) * 34 * e, wave_arm=True); o.update(ov or {})
    draw_ovinho(ctx, X_OV, TABLE_Y + 2, t, talk=sp("ovinho"), **o)
    k = dict(mood='laugh' if sp("canela") else 'diva', pose='hip', jump=abs(math.sin(t * 5 + 3)) * 24 * e); k.update(ca or {})
    draw_canela(ctx, X_CA, TABLE_Y + 2, t, talk=sp("canela"), **k)

def hearts_up(ctx, t, x, y, n=5, spread=70):
    for k in range(n):
        ph = (t * 1.2 + k / n) % 1
        star(ctx, x + math.sin(k * 2 + t) * spread, y - ph * 220, 18 * (1 - ph) + 5, hexc('ff7fb6'))

# ================================================================ cenas
def s_intro(ctx, t, T):
    draw_bg(ctx, t)
    tv0, tvd, tv1 = Ln("intro", 0); s1, d1, e1 = Ln("intro", 1); s2 = Ln("intro", 2)[0]; s3 = Ln("intro", 3)[0]
    s4, d4, e4 = Ln("intro", 4); s5, d5, e5 = Ln("intro", 5); s6, d6, e6 = Ln("intro", 6)
    jump_out = tv1 + 0.1
    # TV na parede: a Lia aparece dentro dela falando e acenando
    tx, ty, tw, th = 540, 620, 380, 420
    ctx.save(); ctx.translate(tx, ty)
    rrect(ctx, -tw / 2 - 26, -th / 2 - 26, tw + 52, th + 52, 34); fill_stroke(ctx, hexc('ff7fb6'), 7)
    rrect(ctx, -tw / 2, -th / 2, tw, th, 18); ctx.set_source_rgb(*hexc('fff0f6') if t < jump_out else hexc('1b1b24')); ctx.fill()
    for k in (-1, 1):
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.move_to(k * 40, -th / 2 - 26); ctx.line_to(k * 110, -th / 2 - 110); ctx.stroke()
        ctx.arc(k * 110, -th / 2 - 110, 12, 0, 2 * math.pi); fill_stroke(ctx, hexc('ffd23f'), 4)
    ctx.restore()
    if t < jump_out:
        ctx.save(); rrect(ctx, tx - tw / 2, ty - th / 2, tw, th, 18); ctx.clip()
        lia2d(ctx, "intro", t, x=tx, feet=ty + th / 2 + 330, s=0.95, armL="wave", armR="talk")
        ctx.restore()
        if t < tv0 + 0.4: text_c(ctx, "AO VIVO!", tx, ty - th / 2 - 50, 56, RED, outline=(1, 1, 1), ow=12)
    else:
        text_c(ctx, "ESPECIAL!", tx, ty + 14, 54, hexc('ffd23f'), outline=INK, ow=8)
    if jump_out <= t < jump_out + 0.3:
        ctx.set_source_rgba(1, 1, 1, 1 - (t - jump_out) / 0.3); ctx.paint()
    stage_begin(ctx)
    # a Lia pula da TV para trás da mesa
    jp = clamp((t - jump_out) / 0.7) if t > jump_out else 0
    joy = t > s6 - 0.1
    if jp > 0:
        x, y = hop(jp, (tx, TABLE_Y + (ty + 330 - TABLE_Y) / ZOOM), (X_LIA, LIA_FEET), 200)
        sc = lerp(0.95, LIA_S, jp)
        if s4 < t < e4 + 0.3: aL, aR, md = "face", "face", "laugh"
        elif s5 < t < e5 + 0.5: aL, aR, md = "heart", "heart", "happy"
        elif joy: aL, aR, md = "dance", "dance", "laugh"
        else: aL, aR, md = "wave", "talk", None
        lia2d(ctx, "intro", t, x=x, feet=y, s=sc, armL=aL, armR=aR, mood=md, jump=abs(math.sin(t * 6)) * 20 if joy else 0)
    table(ctx, t)
    confetti(ctx, t, jump_out, 540, 800, 3.2)
    crew(ctx, t, "intro", energy=0.4 if t < s1 else (1.7 if joy else 1.0),
         ov=dict(mood='shock' if s4 < t < s6 else 'happy', sweat=s4 < t < e4 + 1, shake=1 if s4 < t < e4 else 0,
                 jump=(abs(math.sin(t * 10)) * 120 if joy else abs(math.sin(t * 5)) * 30)),
         ca=dict(spin=clamp(1 - (t - s3) / 0.6) if t > s3 else 0))
    if joy:
        q = back_out(clamp((t - s6) / 0.3))
        ctx.save(); ctx.translate(X_OV + 150, 1080); ctx.scale(q, q); ctx.rotate(-0.1)
        text_c(ctx, "SEM OVO!!!", 0, 0, 70, hexc('ffd23f'), outline=RED, ow=12); ctx.restore()
        confetti(ctx, t, s6 + 0.2, X_OV + 60, 1200, 2.5)
    stage_end(ctx)
    draw_dialogue(ctx, "intro", t)

INGR = ["2 maçãs", "1 colher (sopa) de mel", "Canela em pó", "2 colheres (sopa) de aveia", "Iogurte natural para servir"]
ITEMS_X = [400, 470, 540, 610, 680]

def table_item(ctx, i, x, y, s, t):
    if i == 0: apple(ctx, x, y - 50 * s, 0.6 * s, t, 'happy', seed=1)
    elif i == 1: honey_jar(ctx, x, y - 60 * s, 0) if s > 0 else None
    elif i == 2:
        ctx.save(); ctx.translate(x, y - 50); rrect(ctx, -22, -50, 44, 100, 10); fill_stroke(ctx, hexc('9a5326'), 5); ctx.restore()
    elif i == 3: oat_bag(ctx, x, y - 70, 0)
    else: yogurt(ctx, x, y - 40, 1.0)

def s_ingr(ctx, t, T):
    draw_bg(ctx, t)
    p = ease_out(t / 0.45)
    np_ = narr_progress("ingr", t)
    ctx.save(); ctx.translate(0, (1 - p) * -900)
    rrect(ctx, 70, 180, W - 140, 500, 40); fill_stroke(ctx, (1, 1, 1), 7)
    font(ctx, 40); pw = ctx.text_extents("INGREDIENTES").x_advance + 70
    rrect(ctx, W / 2 - pw / 2, 150, pw, 70, 35); fill_stroke(ctx, RED, 6)
    text_c(ctx, "INGREDIENTES", W / 2, 200, 40, (1, 1, 1))
    shown = []
    for i, item in enumerate(INGR):
        ti = i / len(INGR) * 0.9
        q = back_out(clamp((np_ - ti) / 0.05)) if t > Ln("ingr", 0)[0] else 0
        if q <= 0: continue
        shown.append((i, ti))
        y = 290 + i * 86
        if ti <= np_ < ti + 0.9 / len(INGR):
            ctx.set_source_rgba(*hexc('ffd84d'), 0.6); rrect(ctx, 110, y - 58, W - 220, 80, 20); ctx.fill()
        ctx.save(); ctx.translate(140, y - 16); ctx.scale(q, q)
        ctx.new_path(); ctx.arc(0, 0, 26, 0, 2 * math.pi); fill_stroke(ctx, GOLD, 5)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.move_to(-12, 0); ctx.line_to(-3, 10); ctx.line_to(14, -10); ctx.stroke()
        ctx.restore()
        font(ctx, 46); ctx.set_source_rgba(*INK, clamp(q)); ctx.move_to(190, y); ctx.show_text(item)
    ctx.restore()
    s1, d1, e1 = Ln("ingr", 1); s2 = Ln("ingr", 2)[0]
    # a Lia vai colocando cada ingrediente na mesa (a mão vai até o item)
    cur = shown[-1][0] if shown and np_ < 0.97 else None
    tgtR = (ITEMS_X[cur] + 20, TABLE_Y - 40) if cur is not None else None
    stage_begin(ctx)
    lia2d(ctx, "ingr", t, armL="talk", armR="talk" if tgtR is None else "rest", targetR=tgtR)
    table(ctx, t)
    for i, ti in shown:
        q = back_out(clamp((np_ - ti) / 0.08))
        table_item(ctx, i, ITEMS_X[i], TABLE_Y - (1 - q) * 120, 1.0, t)
    crew(ctx, t, "ingr", energy=0.9, ce=dict(mood='smug' if t > s2 else 'diva'))
    if t > s1 - 0.5:   # Seu Pão rabugento sobe na mesa e depois sai rolando
        pp = back_out(clamp((t - (s1 - 0.5)) / 0.4))
        out = ease_in_out((t - s2 - 1.3) / 0.7) if t > s2 + 1.3 else 0
        draw_pao(ctx, lerp(250, -300, out), TABLE_Y - 40, t, 0.7 * pp, 'grumpy' if t < s2 else 'shock', talk=speaking("ingr", t, "pao"), rot=out * 3)
    stage_end(ctx)
    draw_dialogue(ctx, "ingr", t)

def s_cut(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 1", "Corte as maçãs ao meio e tire as sementes")
    n0, nd, ne = Ln("cut", 0); s1 = Ln("cut", 1)[0]
    np_ = narr_progress("cut", t)
    cut = [clamp((np_ - 0.05 - k * 0.2) / 0.15) for k in range(2)]
    scoop = [clamp((np_ - 0.5 - k * 0.1) / 0.1) for k in range(4)]
    # mão direita da Lia segura a faca e corta; depois a colherzinha
    act = next((k for k in range(2) if 0 < cut[k] < 1), None)
    sc_ = next((i for i in range(4) if 0 < scoop[i] < 1), None)
    if act is not None:
        kx = 430 + act * 200; tgtR = (kx + 20, TABLE_Y - 150 + 110 * abs(math.sin(cut[act] * math.pi * 3)))
    elif sc_ is not None:
        tgtR = (360 + sc_ * 110, TABLE_Y - 60 - 30 * abs(math.sin(t * 12)))
    else:
        tgtR = None
    stage_begin(ctx)
    lia2d(ctx, "cut", t, armL="talk" if tgtR is None else "rest", targetL=(450, TABLE_Y - 60) if tgtR is not None else None,
          armR="talk", targetR=tgtR)
    if act is not None: knife(ctx, tgtR[0] - 10, tgtR[1] + 20, 0.0)
    table(ctx, t)
    tray(ctx, 540, TABLE_Y - 18, 560)
    for k in range(2):
        cx = 430 + k * 200
        if cut[k] < 1:
            apple(ctx, cx, TABLE_Y - 80 - abs(math.sin(t * 6 + k)) * 10, 0.75, t, 'scared' if cut[k] > 0 else 'happy', seed=k)
        else:
            for j in range(2):
                i = k * 2 + j
                apple_half(ctx, cx - 55 + j * 110, TABLE_Y - 50, 0.7, seeds=scoop[i] < 1, seed=i, rot=(j - 0.5) * 0.2)
                if 0 < scoop[i] < 1:
                    for q in range(4):
                        ctx.arc(cx - 55 + j * 110 + q * 12, TABLE_Y - 60 - 160 * scoop[i] + 200 * scoop[i] ** 2, 5, 0, 2 * math.pi)
                        ctx.set_source_rgb(*hexc('5a3418')); ctx.fill()
    nh = sum(1 for c in cut if c >= 1) * 2
    if nh and t < s1: later(counter, ctx, nh, 4, "METADES", (t - n0) * 2, y=490)
    crew(ctx, t, "cut", energy=1.0)
    if t > s1: hearts_up(ctx, t, X_BR, TABLE_Y - 280, 4, 40)
    stage_end(ctx)
    draw_dialogue(ctx, "cut", t)

def s_season(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 2", "Mel + bastante canela + aveia por cima")
    n0, nd, ne = Ln("season", 0); s1, d1, e1 = Ln("season", 1); s2, d2, e2 = Ln("season", 2); s3, d3, e3 = Ln("season", 3)
    np_ = narr_progress("season", t)
    honey = clamp((np_ - 0.05) / 0.25); oats = clamp((np_ - 0.7) / 0.25)
    cin = max(clamp((np_ - 0.35) / 0.3) if t < s1 else 1, clamp((t - s1) / d1))
    hug = t > s3 - 0.2
    stage_begin(ctx)
    if 0 < honey < 1:   # a Lia despeja o mel passando por cima das metades
        hx = 360 + honey * 360
        lia2d(ctx, "season", t, armL="talk", targetR=(hx + 40, TABLE_Y - 200), hold=lambda c, x, y: honey_jar(c, x - 10, y + 30, -2.3))
        stream(ctx, hx, TABLE_Y - 150, hx - 10, TABLE_Y - 50, hexc('f5b324'), 10, 0.9)
    elif 0 < oats < 1:
        hx = 360 + oats * 360
        lia2d(ctx, "season", t, armL="talk", targetR=(hx + 40, TABLE_Y - 220), hold=lambda c, x, y: oat_bag(c, x - 10, y + 40, -2.5))
        powder(ctx, t, n0 + nd * 0.7, n0 + nd * 0.95, (hx, TABLE_Y - 180), (540, TABLE_Y - 50), n=30, seed=6, spread=110)
    elif hug:   # abraço no Leite Condensado
        lia2d(ctx, "season", t, armL="front", armR="front", lean=0.12 * ease_out((t - s3 + 0.2) / 0.5), mood='laugh' if t > e3 else None)
    else:
        lia2d(ctx, "season", t, armL="talk", armR="hip" if s1 < t < e1 else "talk", mood='laugh' if s1 < t < e1 else None)
    table(ctx, t)
    tray(ctx, 540, TABLE_Y - 18, 560)
    for i in range(4):
        apple_half(ctx, 375 + i * 110, TABLE_Y - 50, 0.7, seeds=False, honey=honey, cin=cin, oats=oats, seed=i)
    if s1 - 0.2 < t < e1 + 0.4:
        powder(ctx, t, s1, e1 + 0.3, (X_CA, TABLE_Y - 420), (540, TABLE_Y - 60), n=90, seed=4, spread=90)
    if 0 < honey < 1: later(counter, ctx, 1, 0, "1 COLHER DE MEL", (t - n0) * 2, y=490)
    elif 0.35 <= np_ < 0.7 or s1 < t < e1: later(counter, ctx, 1, 0, "BASTANTE CANELA!", (t - n0 - nd * 0.35) * 2, y=490)
    elif 0 < oats and t < s1: later(counter, ctx, 2, 0, "2 COLHERES DE AVEIA", (t - n0 - nd * 0.7) * 2, y=490)
    crew(ctx, t, "season", energy=1.0,
         ca=dict(mood='shout' if s1 < t < e1 else 'diva', pose='shake' if s1 < t < e1 else 'hip', shake=1 if s1 < t < e1 else 0, spot=s1 < t < e1),
         ov=dict(sugar=clamp((t - s1 - 0.5) / 1.5)))
    if t > s2 - 0.4:
        pp = back_out(clamp((t - s2 + 0.4) / 0.4))
        hx = ease_out((t - s3) / 0.6) if t > s3 else 0
        draw_lata(ctx, lerp(690, 600, hx), TABLE_Y + 4, t, 0.62 * pp, 'joy' if t > s3 + 0.4 else 'cry', talk=speaking("season", t, "leite"),
                  jump=abs(math.sin(t * 8)) * 40 if t > s3 + 0.4 else 0)
        if hug: hearts_up(ctx, t, 600, TABLE_Y - 200, 6, 80)
    stage_end(ctx)
    draw_dialogue(ctx, "season", t)

def s_air(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 3", "Airfryer preaquecida: 180 °C por 15 min")
    n0, nd, ne = Ln("air", 0); s1 = Ln("air", 1)[0]; s2 = Ln("air", 2)[0]
    np_ = narr_progress("air", t)
    pre = clamp((np_ - 0.05) / 0.2)
    mins = 15 - 15 * clamp((t - (n0 + nd * 0.5)) / (T - (n0 + nd * 0.5) - 0.8))
    out = 1 if np_ < 0.45 or t > T - 2.6 else 0
    timer = f"{int(mins):02d}:{int((mins % 1) * 60):02d}"
    AX, AS = 420, 0.55
    # a Lia empurra/puxa o cesto e dança enquanto espera
    hand = (AX + 5, TABLE_Y - 60 + 33 * out)
    waiting = np_ >= 0.55 and t < T - 2.6
    stage_begin(ctx)
    lia2d(ctx, "air", t, armL="rest" if not waiting else "dance", targetL=hand if not waiting else None,
          armR="talk" if not waiting else "dance", jump=abs(math.sin(t * 6)) * 18 if waiting else 0)
    table(ctx, t)
    ctx.save(); ctx.translate(AX, TABLE_Y); ctx.scale(AS, AS)
    airfryer(ctx, 0, 0, t, basket_out=out, temp="180°", timer=timer, on=pre > 0.5)
    ctx.restore()
    if out:
        baked = clamp((15 - mins) / 15)
        for i in range(4): apple_half(ctx, AX - 60 + i * 40, TABLE_Y - 75 + 33, 0.32, seeds=False, honey=1, cin=1, oats=1, baked=baked, seed=i)
    if pre > 0.5: steam(ctx, AX, TABLE_Y - 260, t, 3, 0.35)
    if 0.45 <= np_: later(counter, ctx, 1, 0, timer, (t - n0 - nd * 0.45) * 2, y=490)
    else: later(counter, ctx, 1, 0, "180 °C", (t - n0) * 2, y=490)
    crew(ctx, t, "air", energy=1.3, br=dict(x=AX, y=TABLE_Y - 230, mood='happy'),   # Brócolis dança em cima da airfryer
         ov=dict(mood='happy', jump=abs(math.sin(t * 4)) * 50 if t > s1 else abs(math.sin(t * 5)) * 30, fan=s1 < t < s2),
         ce=dict(tan=clamp((t - s2) / 1.2), shades=clamp((t - s2) / 0.4)))
    if t > s1:
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            ctx.set_source_rgba(1, 0.75, 0.5, 0.5 * (1 - ph)); ctx.set_line_width(8)
            x0 = AX + (k - 1) * 50
            ctx.move_to(x0, 1000 - ph * 200); ctx.curve_to(x0 - 40, 960 - ph * 200, x0 + 40, 920 - ph * 200, x0, 880 - ph * 200); ctx.stroke()
    stage_end(ctx)
    draw_dialogue(ctx, "air", t)

def s_end(ctx, t, T):
    draw_bg(ctx, t)
    b0, bd, b1 = Ln("end", 4)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 300); ctx.scale(p, p); ctx.rotate(-0.04)
    text_c(ctx, "RECEITA PRONTA!", 0, 0, 100, RED, outline=(1, 1, 1), ow=24)
    q = back_out(clamp((t - 0.5) / 0.5)); ctx.scale(q, q)
    text_c(ctx, "Maçã assada na airfryer", 0, 96, 60, GREEN, outline=(1, 1, 1), ow=16)
    text_c(ctx, "para sua festa", 0, 160, 52, hexc('ff7fb6'), outline=(1, 1, 1), ow=14); ctx.restore()
    n0, nd, ne = Ln("end", 0); s1 = Ln("end", 1)[0]
    kiss = t > b0 - 0.1
    # a Lia serve o iogurte, comemora e no fim manda beijinho
    stage_begin(ctx)
    if t < s1:
        lia2d(ctx, "end", t, armL="talk", targetR=(420 + 100 * int(clamp((t - n0) / nd) * 3.99), TABLE_Y - 120))
    elif not kiss:
        lia2d(ctx, "end", t, armL="dance", armR="dance", mood='laugh' if not lia_talking("end", t) else None, jump=abs(math.sin(t * 6)) * 24)
    else:
        u = (t - b0) / bd
        lia2d(ctx, "end", t, armL="heart", armR="mouth" if u < 0.55 else "up", mood='closed' if u < 0.55 else 'laugh')
        hearts_up(ctx, t, X_LIA + 120, 1000, 8, 120)
    table(ctx, t)
    ellipse(ctx, 540, TABLE_Y - 10, 250, 46); fill_stroke(ctx, (1, 1, 1), 6)
    for i in range(4):
        qq = back_out(clamp((t - 0.2 - i * 0.12) / 0.3))
        if qq > 0:
            ax = 405 + i * 90
            apple_half(ctx, ax, TABLE_Y - 40 - (1 - qq) * 300 - abs(math.sin(t * 6 + i)) * 6, 0.62, seeds=False, honey=1, cin=1, oats=1, baked=0.8, seed=i)
            yq = clamp((t - n0 - i * nd / 4) / 0.4)
            if yq > 0:
                ctx.save(); ctx.translate(ax, TABLE_Y - 55); ctx.scale(yq, yq)
                ctx.arc(0, 0, 20, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
    for i in range(8):
        a = 0.5 + 0.5 * math.sin(t * 6 + i * 1.3); ang = i / 8 * 2 * math.pi
        sparkle(ctx, 540 + 330 * math.cos(ang), 1000 + 120 * math.sin(ang), 24 * a + 8, a)
    confetti(ctx, t, s1 + 0.1, 540, 900, 3.5)
    crew(ctx, t, "end", energy=1.9, ca=dict(mood='laugh', pose='kiss' if speaking("end", t, "canela") or kiss else 'hip'),
         ce=dict(tan=1, shades=1))
    draw_lata(ctx, 640, TABLE_Y + 4, t, 0.5, 'joy', jump=abs(math.sin(t * 6 + 2)) * 40)
    draw_pao(ctx, 250, TABLE_Y - 40, t, 0.5, 'proud' if False else 'sleep', rot=math.sin(t * 5) * 0.1)
    stage_end(ctx)
    draw_dialogue(ctx, "end", t)

SCENE_FUNCS = {"intro": s_intro, "ingr": s_ingr, "cut": s_cut, "season": s_season, "air": s_air, "end": s_end}

def sfx_events(Ln, starts, T):
    ev = [dict(sfx="pop", t=max(0, starts[n] - 0.12), gain=0.5) for n in ORDER[1:]]
    tv1 = Ln("intro", 0)[2]
    ev += [dict(sfx="sparkle", t=tv1 + 0.1, gain=0.8), dict(sfx="pop", t=tv1 + 0.75, gain=0.7)]
    ev.append(dict(sfx="sparkle", t=Ln("intro", 6)[0], gain=0.7))
    n0, nd, _ = Ln("ingr", 0)
    ev += [dict(sfx="pop", t=n0 + nd * (i / 5 * 0.9), gain=0.35) for i in range(5)]
    ev.append(dict(sfx="trip", t=Ln("ingr", 2)[0] + 1.4, gain=0.5))
    n0, nd, _ = Ln("cut", 0)
    ev += [dict(sfx="chop", t=n0 + nd * (0.05 + k * 0.2 + 0.03), gain=0.6, maxlen=nd * 0.15) for k in range(2)]
    ev += [dict(sfx="pop", t=n0 + nd * (0.5 + k * 0.1 + 0.08), gain=0.35) for k in range(4)]
    s1 = Ln("season", 1)[0]
    ev.append(dict(sfx="sparkle", t=s1, gain=0.6))
    ev.append(dict(sfx="sparkle", t=Ln("season", 3)[0] + 0.3, gain=0.5))
    n0, nd, _ = Ln("air", 0)
    ev.append(dict(sfx="sizzle", t=n0 + nd * 0.5, gain=0.15, kind="bed", dur=T["air"] - nd * 0.5 - 0.6))
    ev.append(dict(sfx="sparkle", t=Ln("end", 1)[0], gain=0.7))
    ev.append(dict(sfx="sparkle", t=Ln("end", 4)[0], gain=0.5))
    return ev
