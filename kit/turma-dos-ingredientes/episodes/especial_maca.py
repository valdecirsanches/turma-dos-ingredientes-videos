"""ESPECIAL DA FAMÍLIA (1x por semana): TODO MUNDO junto, inclusive a CHEF LIA (recorte 3D que sai da TV).
Receita leve na airfryer: maçã assada com mel, canela e aveia. Narração da Lia (voz Keren).
Mídia (MEDIA=pasta): lia_cut.png (recorte sem fundo, 460 px de largura), ola/NNN.png (frames do lia_ola.mp4 540x960),
beijo/NNN.png (frames do lia_beijo.mp4 1080x1920). Áudio da TV: falas/liatv_0.wav (ola) e liatv_1.wav (beijo)."""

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

# palco: todo mundo no chão, a Lia no meio
X_OV, X_BR, X_LIA, X_CE, X_CA = 140, 335, 545, 765, 950
BUB_Y = 960
if "BUB" in globals():
    BUB["ovinho"] = dict(c=(320, BUB_Y), tail=(X_OV + 30, 1160), col=(1, 1, 1))
    BUB["canela"] = dict(c=(760, BUB_Y), tail=(X_CA - 20, 1150), col=hexc('ffe3f1'))
    GUEST_COL.update({"lia": (1, 0.9, 0.96), "liatv": (1, 0.9, 0.96), "pao": (1, 0.94, 0.83), "leite": (0.89, 0.94, 1)})
_gb = {"lia": ((545, BUB_Y), (X_LIA, 1080)), "liatv": ((545, 1180), (545, 1000)), "brocolis": ((420, BUB_Y), (X_BR, 1220)),
       "cenoura": ((680, BUB_Y), (X_CE, 1150)), "pao": ((420, BUB_Y), (300, 1200)), "leite": ((640, BUB_Y), (700, 1260))}
GUEST_BUB = {s: dict(_gb) for s in ORDER}
GUEST_BUB["intro"]["liatv"] = ((545, 1180), (545, 1000))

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

def lia(ctx, x, yb, t, scene, s=0.82, pop=1.0, lean=0.0):
    """Chef Lia (recorte 3D). Fala = quica e balança; sempre dançando de leve."""
    im = img("lia_cut.png")
    if im is None or pop <= 0: return
    talk = speaking(scene, t, "lia")
    w, h = im.get_width(), im.get_height()
    bounce = abs(math.sin(t * 9)) * 14 if talk else abs(math.sin(t * 3.2)) * 8
    tilt = (math.sin(t * 6) * 0.05 if talk else math.sin(t * 2.2) * 0.035) + lean
    sq = 1 + (0.025 * math.sin(t * 18) if talk else 0)
    sc = s * back_out(clamp(pop))
    ctx.save(); ctx.translate(x, yb - bounce); ctx.rotate(tilt); ctx.scale(sc, sc * sq)
    ctx.set_source_surface(im, -w / 2, -h); ctx.paint(); ctx.restore()
    if talk:
        for k in range(3):
            ph = (t * 1.4 + k / 3) % 1
            star(ctx, x + 150 + math.sin(k * 2 + t * 3) * 30, yb - h * sc + 40 - ph * 160, 13 * (1 - ph) + 4, hexc('ff7fb6'))

def tv(ctx, t, frame_idx=None, on=1.0, label=None, x=540, y=600, w=360, h=560):
    ctx.save(); ctx.translate(x, y)
    rrect(ctx, -w / 2 - 26, -h / 2 - 26, w + 52, h + 52, 34); fill_stroke(ctx, hexc('ff7fb6'), 7)
    rrect(ctx, -w / 2, -h / 2, w, h, 18); ctx.set_source_rgb(*hexc('1b1b24')); ctx.fill()
    if frame_idx is not None:
        im = img(f"ola/{frame_idx:03d}.png")
        if im:
            ctx.save(); rrect(ctx, -w / 2, -h / 2, w, h, 18); ctx.clip()
            sc = max(w / im.get_width(), h / im.get_height()); ctx.scale(sc, sc)
            ctx.set_source_surface(im, -im.get_width() / 2, -im.get_height() / 2); ctx.paint(); ctx.restore()
    elif label:
        rnd = random.Random(int(t * 20))
        for _ in range(60):
            ctx.rectangle(rnd.uniform(-w / 2, w / 2 - 8), rnd.uniform(-h / 2, h / 2 - 4), 8, 4); ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.1, 0.4)); ctx.fill()
        text_c(ctx, label, 0, 10, 44, hexc('ffd23f'), outline=INK, ow=8)
    for k in (-1, 1):   # anteninhas
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.move_to(k * 40, -h / 2 - 26); ctx.line_to(k * 110, -h / 2 - 110); ctx.stroke()
        ctx.arc(k * 110, -h / 2 - 110, 12, 0, 2 * math.pi); fill_stroke(ctx, hexc('ffd23f'), 4)
    ctx.restore()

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

def party(ctx, t, scene, energy=1.0, lia_pop=1.0, lia_lean=0.0, extra=None):
    """todo mundo no chão, sempre se mexendo (alegria total)"""
    e = energy
    def sp(w): return speaking(scene, t, w)
    draw_brocolis(ctx, X_BR, FLOOR + 10, t, 0.58, 'proud' if sp("brocolis") else 'happy', talk=sp("brocolis"),
                  jump=abs(math.sin(t * 5 + 1)) * 28 * e, rot=math.sin(t * 5) * 0.06 * e)
    lia(ctx, X_LIA, FLOOR + 90, t, scene, pop=lia_pop, lean=lia_lean)
    draw_cenoura(ctx, X_CE, FLOOR + 10, t, 0.62, 'smug' if sp("cenoura") else 'diva', talk=sp("cenoura"),
                 jump=abs(math.sin(t * 5 + 2)) * 26 * e, rot=math.sin(t * 5 + 2) * 0.06 * e, **(extra or {}).get("cenoura", {}))
    o = dict(mood='happy', jump=abs(math.sin(t * 5)) * 34 * e, wave_arm=True); o.update((extra or {}).get("ovinho", {}))
    draw_ovinho(ctx, X_OV, FLOOR, t, talk=sp("ovinho"), **o)
    c = dict(mood='laugh' if sp("canela") else 'diva', pose='hip', jump=abs(math.sin(t * 5 + 3)) * 24 * e); c.update((extra or {}).get("canela", {}))
    draw_canela(ctx, X_CA, FLOOR, t, talk=sp("canela"), **c)

# ================================================================ cenas
def s_intro(ctx, t, T):
    draw_bg(ctx, t)
    tv0, tvd, tv1 = Ln("intro", 0); s1, d1, e1 = Ln("intro", 1); s2 = Ln("intro", 2)[0]; s3 = Ln("intro", 3)[0]
    s4, d4, e4 = Ln("intro", 4); s5 = Ln("intro", 5)[0]; s6, d6, e6 = Ln("intro", 6)
    jump_out = tv1 + 0.1
    if t < jump_out:
        fi = int(clamp((t - tv0) / tvd) * 64) + 1 if t >= tv0 else 1
        tv(ctx, t, frame_idx=min(65, fi))
        if t < tv0:
            q = back_out(clamp(t / 0.5)); text_c(ctx, "AO VIVO!", 540, 300 + 0 * q, 60, RED, outline=(1, 1, 1), ow=14)
    else:
        tv(ctx, t, label="ESPECIAL!")
    # flash quando a Lia pula da TV
    if jump_out <= t < jump_out + 0.35:
        ctx.set_source_rgba(1, 1, 1, 1 - (t - jump_out) / 0.35); ctx.paint()
    confetti(ctx, t, jump_out, 540, 700, 3.2)
    lp = clamp((t - jump_out) / 0.45) if t > jump_out else 0
    joy = t > s6 - 0.1
    party(ctx, t, "intro", energy=0.4 if t < s1 else (1.6 if joy else 1.0), lia_pop=lp,
          extra={"ovinho": dict(mood='shock' if s4 < t < s6 else 'happy', sweat=s4 < t < e4 + 1, shake=1 if s4 < t < e4 else 0,
                               jump=(abs(math.sin(t * 10)) * 110 if joy else abs(math.sin(t * 5)) * 30)),
                 "canela": dict(spin=clamp(1 - (t - s3) / 0.6) if t > s3 else 0)})
    if joy:   # Ovinho explode de alegria
        q = back_out(clamp((t - s6) / 0.3))
        ctx.save(); ctx.translate(X_OV + 120, 1150); ctx.scale(q, q); ctx.rotate(-0.1)
        text_c(ctx, "SEM OVO!!!", 0, 0, 74, hexc('ffd23f'), outline=RED, ow=12); ctx.restore()
        confetti(ctx, t, s6 + 0.2, X_OV + 60, 1200, 2.5)
    draw_dialogue(ctx, "intro", t)

INGR = ["2 maçãs", "1 colher (sopa) de mel", "Canela em pó", "2 colheres (sopa) de aveia", "Iogurte natural para servir"]

def s_ingr(ctx, t, T):
    draw_bg(ctx, t)
    p = ease_out(t / 0.45)
    np_ = narr_progress("ingr", t)
    ctx.save(); ctx.translate(0, (1 - p) * -900)
    rrect(ctx, 70, 180, W - 140, 640, 40); fill_stroke(ctx, (1, 1, 1), 7)
    font(ctx, 40); pw = ctx.text_extents("INGREDIENTES").x_advance + 70
    rrect(ctx, W / 2 - pw / 2, 150, pw, 70, 35); fill_stroke(ctx, RED, 6)
    text_c(ctx, "INGREDIENTES", W / 2, 200, 40, (1, 1, 1))
    for i, item in enumerate(INGR):
        ti = i / len(INGR) * 0.9
        q = back_out(clamp((np_ - ti) / 0.05)) if t > Ln("ingr", 0)[0] else 0
        if q <= 0: continue
        y = 320 + i * 105
        if ti <= np_ < ti + 0.9 / len(INGR):
            ctx.set_source_rgba(*hexc('ffd84d'), 0.6); rrect(ctx, 110, y - 58, W - 220, 80, 20); ctx.fill()
        ctx.save(); ctx.translate(140, y - 16); ctx.scale(q, q)
        ctx.new_path(); ctx.arc(0, 0, 26, 0, 2 * math.pi); fill_stroke(ctx, GOLD, 5)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.move_to(-12, 0); ctx.line_to(-3, 10); ctx.line_to(14, -10); ctx.stroke()
        ctx.restore()
        font(ctx, 46); ctx.set_source_rgba(*INK, clamp(q)); ctx.move_to(190, y); ctx.show_text(item)
        if i == 0: apple(ctx, 860, y - 20, 0.4 * q, t, 'happy', seed=1)
    ctx.restore()
    s1, d1, e1 = Ln("ingr", 1); s2 = Ln("ingr", 2)[0]
    pp = back_out(clamp((t - (s1 - 0.5)) / 0.4)) if t > s1 - 0.5 else 0
    party(ctx, t, "ingr", energy=0.8, extra={"cenoura": dict(shake=0)})
    if pp > 0:   # Seu Pão rabugento aparece na frente, depois sai rolando
        out = ease_in_out((t - s2 - 1.2) / 0.7) if t > s2 + 1.2 else 0
        draw_pao(ctx, lerp(250, -300, out), 1300, t, 0.75 * pp, 'grumpy' if t < s2 else 'shock', talk=speaking("ingr", t, "pao"), rot=out * 3)
    draw_dialogue(ctx, "ingr", t)

def s_cut(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 1", "Corte as maçãs ao meio e tire as sementes")
    n0, nd, ne = Ln("cut", 0); s1 = Ln("cut", 1)[0]
    np_ = narr_progress("cut", t)
    cut = [clamp((np_ - 0.05 - k * 0.2) / 0.15) for k in range(2)]
    scoop = [clamp((np_ - 0.5 - k * 0.1) / 0.1) for k in range(4)]
    tray(ctx, 540, 820)
    for k in range(2):
        cx = 380 + k * 320
        if cut[k] < 1:
            apple(ctx, cx, 740 - abs(math.sin(t * 6 + k)) * 12, 0.95, t, 'scared' if cut[k] > 0 else 'happy', seed=k)
            if 0 < cut[k]: knife(ctx, cx + 30, 560 + 160 * math.sin(cut[k] * math.pi), 0.0)
        else:
            for j in range(2):
                i = k * 2 + j
                apple_half(ctx, cx - 70 + j * 140, 770, 0.85, seeds=scoop[i] < 1, seed=i, rot=(j - 0.5) * 0.2)
                if 0 < scoop[i] < 1:   # sementes pulando fora
                    for q in range(4):
                        ctx.arc(cx - 70 + j * 140 + q * 14, 760 - 160 * scoop[i] + 200 * scoop[i] ** 2, 5, 0, 2 * math.pi)
                        ctx.set_source_rgb(*hexc('5a3418')); ctx.fill()
    nh = sum(1 for c in cut if c >= 1) * 2
    if nh and t < s1: counter(ctx, nh, 4, "METADES", (t - n0) * 2, y=530)
    party(ctx, t, "cut", energy=1.0, extra={"ovinho": dict(mood='happy', jump=abs(math.sin(t * 5)) * 30)})
    if t > s1:   # Brócolis faz um "joinha" com estrelinhas
        for k in range(4):
            ph = (t * 1.5 + k / 4) % 1; star(ctx, X_BR + 60, FLOOR - 340 - ph * 160, 14 * (1 - ph) + 4)
    draw_dialogue(ctx, "cut", t)

def s_season(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 2", "Mel + bastante canela + aveia por cima")
    n0, nd, ne = Ln("season", 0); s1, d1, e1 = Ln("season", 1); s2, d2, e2 = Ln("season", 2); s3, d3, e3 = Ln("season", 3)
    np_ = narr_progress("season", t)
    honey = clamp((np_ - 0.05) / 0.25); cin = clamp((np_ - 0.35) / 0.3) if t < s1 else 1; oats = clamp((np_ - 0.7) / 0.25)
    cin = max(cin, clamp((t - s1) / d1))
    tray(ctx, 540, 820)
    for i in range(4):
        apple_half(ctx, 300 + i * 160, 770, 0.85, seeds=False, honey=honey, cin=cin, oats=oats, seed=i)
    if 0 < honey < 1:
        honey_jar(ctx, 520 + honey * 200, 600, -2.2)
        stream(ctx, 480 + honey * 200, 640, 300 + honey * 480, 760, hexc('f5b324'), 10, 0.9)
    if 0 < oats < 1:
        oat_bag(ctx, 380 + oats * 300, 600, -2.4)
        powder(ctx, t, n0 + nd * 0.7, n0 + nd * 0.95, (380 + oats * 300, 620), (540, 770), n=40, seed=6, spread=120)
    if s1 - 0.2 < t < e1 + 0.4:   # chuva de canela vinda da própria Dona Canela
        powder(ctx, t, s1, e1 + 0.3, (X_CA, FLOOR - 420), (540, 770), n=90, seed=4, spread=90)
    if 0 < honey < 1: counter(ctx, 1, 0, "1 COLHER DE MEL", (t - n0) * 2, y=530)
    elif 0.35 <= np_ < 0.7 or s1 < t < e1: counter(ctx, 1, 0, "BASTANTE CANELA!", (t - n0 - nd * 0.35) * 2, y=530)
    elif 0 < oats and t < s1: counter(ctx, 2, 0, "2 COLHERES DE AVEIA", (t - n0 - nd * 0.7) * 2, y=530)
    hug = t > s3 - 0.2
    party(ctx, t, "season", energy=1.0, lia_lean=(-0.12 * ease_out((t - s3 + 0.2) / 0.5) if hug else 0),
          extra={"canela": dict(mood='shout' if s1 < t < e1 else 'diva', pose='shake' if s1 < t < e1 else 'hip', shake=1 if s1 < t < e1 else 0,
                                spot=s1 < t < e1),
                 "ovinho": dict(sugar=clamp((t - s1 - 0.5) / 1.5))})
    if t > s2 - 0.4:   # Leite Condensado chora e ganha abraço
        pp = back_out(clamp((t - s2 + 0.4) / 0.4))
        hx = ease_out((t - s3) / 0.6) if t > s3 else 0
        draw_lata(ctx, lerp(760, 640, hx), 1330, t, 0.7 * pp, 'joy' if t > s3 + 0.4 else 'cry', talk=speaking("season", t, "leite"),
                  jump=abs(math.sin(t * 8)) * 40 if t > s3 + 0.4 else 0)
        if hug:
            for k in range(5):
                ph = (t * 1.2 + k / 5) % 1
                star(ctx, 600 + math.sin(k * 2 + t) * 70, 1150 - ph * 220, 18 * (1 - ph) + 5, hexc('ff7fb6'))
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
    ctx.save(); ctx.translate(540, 900); ctx.scale(0.8, 0.8)
    airfryer(ctx, 0, 0, t, basket_out=out, temp="180°", timer=timer, on=pre > 0.5)
    ctx.restore()
    if out:
        baked = clamp((15 - mins) / 15)
        for i in range(4): apple_half(ctx, 420 + i * 80, 800, 0.55, seeds=False, honey=1, cin=1, oats=1, baked=baked, seed=i)
    if pre > 0.5: steam(ctx, 540, 520, t, 3, 0.4)
    if 0.45 <= np_: counter(ctx, 1, 0, timer, (t - n0 - nd * 0.45) * 2, y=530)
    else: counter(ctx, 1, 0, "180 °C", (t - n0) * 2, y=530)
    party(ctx, t, "air", energy=1.2,
          extra={"ovinho": dict(mood='happy', jump=abs(math.sin(t * 4)) * 50 if t > s1 else 0, fan=s1 < t < s2),
                 "cenoura": dict(tan=clamp((t - s2) / 1.2), shades=clamp((t - s2) / 0.4))})
    if t > s1:   # cheirinho subindo
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            ctx.set_source_rgba(1, 0.75, 0.5, 0.5 * (1 - ph)); ctx.set_line_width(8)
            x0 = 540 + (k - 1) * 60
            ctx.move_to(x0, 600 - ph * 200); ctx.curve_to(x0 - 40, 560 - ph * 200, x0 + 40, 520 - ph * 200, x0, 480 - ph * 200); ctx.stroke()
    draw_dialogue(ctx, "air", t)

def s_end(ctx, t, T):
    b0, bd, b1 = Ln("end", 4)
    if t >= b0 - 0.05:   # despedida: a Lia em tela cheia mandando beijinho
        fi = min(47, int(clamp((t - b0) / bd) * 46) + 1)
        im = img(f"beijo/{fi:03d}.png")
        if im: ctx.set_source_surface(im, 0, 0); ctx.paint()
        for k in range(10):
            ph = (t * 0.9 + k / 10) % 1
            star(ctx, 100 + k * 95, 1700 - ph * 900, 22 * (1 - ph) + 6, hexc('ff7fb6'))
        return
    draw_bg(ctx, t)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 300); ctx.scale(p, p); ctx.rotate(-0.04)
    text_c(ctx, "RECEITA PRONTA!", 0, 0, 100, RED, outline=(1, 1, 1), ow=24)
    q = back_out(clamp((t - 0.5) / 0.5)); ctx.scale(q, q)
    text_c(ctx, "Maçã assada na airfryer", 0, 96, 60, GREEN, outline=(1, 1, 1), ow=16)
    text_c(ctx, "para sua festa", 0, 160, 52, hexc('ff7fb6'), outline=(1, 1, 1), ow=14); ctx.restore()
    s1 = Ln("end", 1)[0]
    ellipse(ctx, 540, 800, 300, 64); fill_stroke(ctx, (1, 1, 1), 6)
    for i in range(4):
        qq = back_out(clamp((t - 0.2 - i * 0.12) / 0.3))
        if qq > 0:
            apple_half(ctx, 340 + i * 135, 780 - (1 - qq) * 300 - abs(math.sin(t * 6 + i)) * 8, 0.9, seeds=False, honey=1, cin=1, oats=1, baked=0.8, seed=i)
            yq = clamp((t - 1.0 - i * 0.3) / 0.4)
            if yq > 0:
                ctx.save(); ctx.translate(340 + i * 135, 760); ctx.scale(yq, yq)
                ctx.arc(0, 0, 26, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.3); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
    if t < s1: yogurt(ctx, 880, 700, 1.0)
    for i in range(8):
        a = 0.5 + 0.5 * math.sin(t * 6 + i * 1.3); ang = i / 8 * 2 * math.pi
        sparkle(ctx, 540 + 330 * math.cos(ang), 760 + 150 * math.sin(ang), 24 * a + 8, a)
    confetti(ctx, t, s1 + 0.1, 540, 900, 3.5)
    party(ctx, t, "end", energy=1.8, extra={"canela": dict(mood='laugh', pose='kiss' if speaking("end", t, "canela") else 'hip'),
                                             "cenoura": dict(tan=1, shades=1)})
    draw_lata(ctx, 640, 1330, t, 0.55, 'joy', jump=abs(math.sin(t * 6 + 2)) * 40)
    draw_pao(ctx, 250, 1300, t, 0.55, 'happy' if False else 'sleep', rot=math.sin(t * 5) * 0.1)
    draw_dialogue(ctx, "end", t)

SCENE_FUNCS = {"intro": s_intro, "ingr": s_ingr, "cut": s_cut, "season": s_season, "air": s_air, "end": s_end}

def sfx_events(Ln, starts, T):
    ev = [dict(sfx="pop", t=max(0, starts[n] - 0.12), gain=0.5) for n in ORDER[1:]]
    tv1 = Ln("intro", 0)[2]
    ev += [dict(sfx="sparkle", t=tv1 + 0.1, gain=0.8), dict(sfx="pop", t=tv1 + 0.15, gain=0.7)]
    ev.append(dict(sfx="sparkle", t=Ln("intro", 6)[0], gain=0.7))
    n0, nd, _ = Ln("ingr", 0)
    ev += [dict(sfx="pop", t=n0 + nd * (i / 5 * 0.9), gain=0.35) for i in range(5)]
    ev.append(dict(sfx="trip", t=Ln("ingr", 2)[0] + 1.3, gain=0.5))
    n0, nd, _ = Ln("cut", 0)
    ev += [dict(sfx="chop", t=n0 + nd * (0.05 + k * 0.2 + 0.07), gain=0.6, maxlen=0.4) for k in range(2)]
    ev += [dict(sfx="pop", t=n0 + nd * (0.5 + k * 0.1 + 0.08), gain=0.35) for k in range(4)]
    s1 = Ln("season", 1)[0]
    ev.append(dict(sfx="sparkle", t=s1, gain=0.6))
    ev.append(dict(sfx="sparkle", t=Ln("season", 3)[0] + 0.3, gain=0.5))
    n0, nd, _ = Ln("air", 0)
    ev.append(dict(sfx="sizzle", t=n0 + nd * 0.5, gain=0.15, kind="bed", dur=T["air"] - nd * 0.5 - 0.6))
    ev.append(dict(sfx="sparkle", t=Ln("end", 1)[0], gain=0.7))
    ev.append(dict(sfx="sparkle", t=Ln("end", 4)[0], gain=0.5))
    return ev
