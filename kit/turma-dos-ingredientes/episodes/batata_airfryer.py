"""EPISÓDIO (Turma dos legumes, 100% desenho animado): Batata-doce rústica na airfryer.
Convidado novo: BATATA-DOCE MAROMBEIRO (voz r4jY5hfuHMGDRJvImtRm), influencer fitness exibido.
Também: Ovinho, Dona Canela (narra), Dona Cenoura e Brócolis (de frango_airfryer.py)."""

import math, random, os
if "draw_bg" in globals():
    _fr = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodes", "frango_airfryer.py")
    exec(compile(open(_fr, encoding="utf-8").read(), _fr, "exec"), globals())

TITLE = "Batata-doce rústica na airfryer"
TOP_BANNER = "BATATA-DOCE CROCANTE SEM FRITAR!"
ORDER = ["intro", "ingr", "cut", "season", "air", "end"]
PAD = 0.6
SCRIPT = {
    "intro": [("ovinho", "Hoje tem receita de MAROMBEIRO na airfryer!", 0.8),
              ("batata", "Fala, galera! Batata-doce na área! Carboidrato do BEM!", 0.4),
              ("canela", "Credo, já chegou suado! Quer uma toalhinha, meu bem?", 0.3),
              ("batata", "Isso não é suor, é BRILHO de academia!", 0.3),
              ("cenoura", "Brilho aqui é comigo, querido.", 0.3),
              ("ovinho", "Lá vem briga de vaidade DE NOVO!", 0.3)],
    "ingr":  [("narr", "Você vai precisar de: duas batatas-doces médias, uma colher de sopa de azeite, sal, páprica defumada e um raminho de alecrim.", 0.5),
              ("brocolis", "Alecrim? Aquele primo cheiroso que também se acha árvore?", 0.3),
              ("canela", "Pois é, tem árvore demais nessa família.", 0.3)],
    "cut":   [("narr", "Lave bem as batatas e corte em gomos, com casca e tudo.", 0.5),
              ("batata", "Gomos?! Finalmente vou ter TANQUINHO!", 0.3),
              ("ovinho", "Eu também quero TANQUINHO!", 0.4)],
    "season": [("narr", "Numa tigela, misture os gomos com o azeite, o sal, a páprica e o alecrim.", 0.5),
               ("batata", "Passa o azeite, que hoje eu vou brilhar no palco!", 0.3),
               ("canela", "E uma pitadinha de canela? Não? Tá bom...", 0.5)],
    "air":   [("narr", "Coloque na airfryer preaquecida a duzentos graus, por vinte e cinco minutos, chacoalhando na metade. Não amontoe o cesto!", 0.5),
              ("batata", "Sauna, galera! Queimando... e ficando CROCANTE!", 0.3),
              ("brocolis", "Chacoalha! Todo mundo dançando!", 0.6)],
    "end":   [("batata", "Crocante por fora, macia por dentro... igualzinho a mim!", 0.9),
              ("cenoura", "Tá bom, tá bom... hoje a estrela é você.", 0.3),
              ("ovinho", "Segue o canal, que sempre temos receitas novas!", 0.3)],
}
GUEST_COL = {"batata": (1, 0.9, 0.86), "cenoura": (1, 0.9, 0.78), "brocolis": (0.86, 0.97, 0.85)}
_gb = {"batata": ((545, 1120), (545, 1250)), "cenoura": ((700, 1120), (720, 1250)), "brocolis": ((380, 1120), (370, 1270))}
GUEST_BUB = {s: dict(_gb) for s in ORDER}
GUEST_BUB["ingr"] = {"brocolis": ((545, 1230), (560, 1290))}
X_BAT = 545

# ---------------------------------------------------------------- convidado novo
def draw_batata(ctx, x, yf, t, s=1.0, mood='proud', talk=False, jump=0.0, flex=0.0, abs_=0.0, tan=0.0, towel=False,
                shake=0.0, rot=0.0, shine=0.0):
    """Batata-doce marombeiro: tubérculo roxo com faixa na testa, bíceps enormes e tanquinho"""
    tk = talk_amt(t, talk)
    ctx.save(); ctx.translate(x + math.sin(t * 60) * 6 * shake, yf - jump); ctx.rotate(rot); ctx.scale(s, s)
    ellipse(ctx, 0, 6, 90, 14); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    # perninhas com tênis
    ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        ctx.move_to(sd * 30, -50); ctx.line_to(sd * 36, -6); ctx.stroke()
        rrect(ctx, sd * 36 - 26, -16, 52, 22, 10); fill_stroke(ctx, hexc('39d0ff'), 4)
    # corpo (batata-doce em pé, gordinha nas pontas)
    skin = mix(hexc('a4455a'), hexc('7a2e2a'), tan * 0.5)
    ctx.move_to(0, -430); ctx.curve_to(110, -430, 130, -300, 115, -200); ctx.curve_to(105, -110, 90, -40, 0, -36)
    ctx.curve_to(-90, -40, -105, -110, -115, -200); ctx.curve_to(-130, -300, -110, -430, 0, -430); ctx.close_path()
    fill_stroke(ctx, skin, 7)
    rnd = random.Random(4)
    ctx.set_source_rgba(*mix(skin, INK, 0.35), 0.6)
    for _ in range(10):
        ellipse(ctx, rnd.uniform(-80, 80), rnd.uniform(-400, -60), rnd.uniform(4, 9), rnd.uniform(2, 4)); ctx.fill()
    if shine > 0:   # "brilho de academia"
        for k in range(4):
            a = 0.5 + 0.5 * math.sin(t * 7 + k * 1.7)
            sparkle(ctx, -90 + k * 60, -380 + (k % 2) * 160, 16 * a * shine + 4, a * shine, (1, 1, 1))
    if tan > 0:   # casquinha crocante
        ctx.set_source_rgba(*hexc('f0b04a'), 0.45 * tan); ctx.set_line_width(5)
        for k in range(6):
            ctx.move_to(-70 + k * 26, -320); ctx.line_to(-80 + k * 28, -120); ctx.stroke()
    if abs_ > 0:   # tanquinho brilhando
        for r in range(3):
            for sd in (-1, 1):
                rrect(ctx, sd * 30 - 22, -230 + r * 46, 44, 38, 12)
                ctx.set_source_rgba(*mix(skin, (1, 1, 1), 0.25), abs_); ctx.fill_preserve()
                ctx.set_source_rgba(*INK, 0.6 * abs_); ctx.set_line_width(4); ctx.stroke()
    # bíceps (flex = 0 relaxado, 1 dupla de bíceps)
    for sd in (-1, 1):
        f = flex if sd > 0 else max(flex, 0.6 * flex)
        sx, sy = sd * 100, -290
        ex, ey = sx + sd * 70, sy - 20 * f + 50 * (1 - f)
        hx, hy = ex + sd * (10 - 10 * f), ey - 90 * f + 60 * (1 - f)
        ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        ctx.set_source_rgb(*skin); ctx.set_line_width(16); ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        bic = 18 + 22 * f + 4 * math.sin(t * 12) * f
        ctx.new_path(); ctx.arc((sx + ex) / 2, (sy + ey) / 2 - 12 * f, bic, 0, 2 * math.pi); fill_stroke(ctx, skin, 5)
        ctx.new_path(); ctx.arc(hx, hy, 17, 0, 2 * math.pi); fill_stroke(ctx, skin, 4)
        rrect(ctx, hx - 16, hy + 8, 32, 14, 6); fill_stroke(ctx, hexc('ff4d6d'), 3)   # munhequeira
    # faixa na testa
    rrect(ctx, -112, -400, 224, 34, 14); fill_stroke(ctx, hexc('ff4d6d'), 5)
    ctx.set_source_rgb(1, 1, 1); ctx.rectangle(-112, -388, 224, 8); ctx.fill()
    # rosto
    fy = -330; bl = blink_at(t, 2.2)
    for sd in (-1, 1):
        eye(ctx, sd * 34, fy, 1.05, bl, big=mood in ('shock',))
        ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(sd * 18, fy - 34 - (6 if mood == 'proud' else 0) * (sd > 0)); ctx.line_to(sd * 52, fy - 42); ctx.stroke()
    if towel:   # toalha no pescoço
        ctx.move_to(-90, -265); ctx.curve_to(-40, -240, 40, -240, 90, -265); ctx.line_to(80, -200); ctx.line_to(55, -205)
        ctx.line_to(60, -250); ctx.curve_to(20, -235, -20, -235, -60, -250); ctx.line_to(-55, -190); ctx.line_to(-80, -195); ctx.close_path()
        fill_stroke(ctx, (1, 1, 1), 5)
    mouth(ctx, 0, fy + 52, 1.0, 'shock' if mood == 'shock' else 'happy', tk)
    if mood == 'proud' and tk < 0.1:   # sorriso de comercial com brilho no dente
        sparkle(ctx, 26, fy + 52, 12 + 4 * math.sin(t * 9), 1.0, (1, 1, 1))
    ctx.restore()

def sweet_potato(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-90, 0); ctx.curve_to(-80, -46, 80, -50, 96, -4); ctx.curve_to(80, 40, -80, 40, -90, 0); ctx.close_path()
    fill_stroke(ctx, hexc('a4455a'), 5); ctx.restore()

def wedge(ctx, x, y, s=1.0, cooked=0.0, rot=0.0, herbs=0.0, paprika=0.0, oil=0.0, seed=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-46, 10); ctx.curve_to(-30, -30, 30, -30, 46, 10); ctx.close_path()
    fill_stroke(ctx, mix(hexc('f59a3a'), hexc('c9621e'), cooked), 4)
    ctx.move_to(-46, 10); ctx.curve_to(-30, -30, 30, -30, 46, 10); ctx.set_line_width(7); ctx.set_source_rgb(*mix(hexc('a4455a'), hexc('5a1f1c'), cooked)); ctx.stroke()
    if oil > 0: ctx.set_source_rgba(1, 1, 1, 0.45 * oil); ellipse(ctx, -8, -6, 14, 4); ctx.fill()
    rnd = random.Random(seed)
    for _ in range(int(8 * paprika)):
        ctx.arc(rnd.uniform(-30, 30), rnd.uniform(-12, 6), 2.6, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('b8321e')); ctx.fill()
    for _ in range(int(4 * herbs)):
        ctx.save(); ctx.translate(rnd.uniform(-26, 26), rnd.uniform(-12, 4)); ctx.rotate(rnd.uniform(0, 3))
        ellipse(ctx, 0, 0, 7, 2); ctx.set_source_rgb(*hexc('3b7d2e')); ctx.fill(); ctx.restore()
    ctx.restore()

def rosemary(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.set_source_rgb(*hexc('6b4a2b')); ctx.set_line_width(5); ctx.move_to(0, 60); ctx.line_to(0, -60); ctx.stroke()
    for k in range(10):
        yy = -54 + k * 11; sd = 1 if k % 2 else -1
        ctx.save(); ctx.translate(0, yy); ctx.rotate(sd * 0.9); ellipse(ctx, sd * 10, 0, 12, 3.5); ctx.set_source_rgb(*hexc('3b7d2e')); ctx.fill(); ctx.restore()
    ctx.restore()

def towel(ctx, x, y, t, wave=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.3 * math.sin(t * 10) * wave)
    rrect(ctx, -50, -10, 100, 70, 10); fill_stroke(ctx, (1, 1, 1), 5)
    ctx.set_source_rgba(*hexc('39d0ff'), 0.7); ctx.rectangle(-50, 40, 100, 10); ctx.fill(); ctx.restore()

INGR = ["2 batatas-doces médias", "1 colher (sopa) de azeite", "Sal a gosto", "Páprica defumada", "1 raminho de alecrim"]

# ================================================================ cenas
def s_intro(ctx, t, T):
    draw_bg(ctx, t)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 330); ctx.scale(p, p); ctx.rotate(-0.04)
    text_c(ctx, "BATATA-DOCE", 0, 0, 120, hexc('a4455a'), outline=(1, 1, 1), ow=24)
    text_c(ctx, "RÚSTICA", 0, 115, 110, ORANGE, outline=(1, 1, 1), ow=22)
    text_c(ctx, "NA AIRFRYER", 0, 210, 80, GREEN, outline=(1, 1, 1), ow=20)
    ctx.restore()
    s0, d0, e0 = Ln("intro", 0); s1, d1, e1 = Ln("intro", 1); s2, d2, e2 = Ln("intro", 2)
    s3, d3, e3 = Ln("intro", 3); s4, d4, e4 = Ln("intro", 4); s5, d5, e5 = Ln("intro", 5)
    fight = s4 - 0.1 < t
    # Batata entra fazendo polichinelo e flexionando
    bin_ = ease_out(clamp((t - (s1 - 0.6)) / 0.6)) if t > s1 - 0.6 else 0
    if bin_ > 0:
        jacks = s1 - 0.6 < t < e1
        draw_batata(ctx, lerp(1300, X_BAT, bin_), FLOOR + 10, t, 0.78, 'proud', talk=speaking("intro", t, "batata"),
                    jump=abs(math.sin(t * 9)) * 60 if jacks else abs(math.sin(t * 4)) * 14,
                    flex=(0.5 + 0.5 * math.sin(t * 6)) if (jacks or s3 < t < e3) else 0.3, shine=1 if t > s3 - 0.2 else 0.4,
                    shake=1 if s4 < t < e5 else 0, towel=s2 + 1.0 < t < s3 + 0.5)
    draw_ovinho(ctx, lerp(-200, HOST_O, ease_out(t / 0.7)), FLOOR, t, 'scared' if t > s5 - 0.2 else 'happy',
                talk=speaking("intro", t, "ovinho"), jump=abs(math.sin(t * 7)) * 50 if t < e0 else 0,
                wave_arm=t < e0, cover_eyes=t > s5, sweat=fight)
    ce = ease_out((t - (s2 - 0.6)) / 0.6) if t > s2 - 0.6 else 0
    if ce > 0:
        draw_canela(ctx, lerp(W + 200, HOST_C, ce), FLOOR, t, 'smug' if t > e2 else 'diva', talk=speaking("intro", t, "canela"),
                    pose='point' if s2 < t < e2 + 0.8 else 'hip', shake=1 if s4 < t < e5 else 0)
        if s2 < t < s3 + 0.6:   # a Canela oferece a toalhinha
            k = ease_out(clamp((t - s2) / 0.4)); towel(ctx, lerp(HOST_C - 40, X_BAT + 120, k * (1 if t > s2 + 1.0 else 0.4)), FLOOR - 300 - 40 * k, t, 1)
    cin = ease_out((t - (s4 - 0.5)) / 0.5) if t > s4 - 0.5 else 0
    if cin > 0:
        for k in range(6):
            a = t * 3 + k
            if t < e4: sparkle(ctx, 720 + 110 * math.cos(a), FLOOR - 260 + 100 * math.sin(a), 18, 0.8)
        draw_cenoura(ctx, 720, FLOOR + 10 + (1 - cin) * 500, t, 0.62, 'smug', talk=speaking("intro", t, "cenoura"),
                     shades=1, jump=abs(math.sin(t * 6)) * 26 if fight else 0, shake=1 if fight else 0)
    if fight:
        for k in range(5):
            ph = (t * 3 + k * 0.2) % 1
            star(ctx, 640 - 40 * ph + k * 6, FLOOR - 360 - 60 * math.sin(ph * math.pi), 14 * (1 - ph) + 4)
    draw_dialogue(ctx, "intro", t)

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
        if i == 0: sweet_potato(ctx, 880, y - 20, 0.55 * q, 0.2)
        if i == 4: rosemary(ctx, 880, y - 20, 0.6 * q, 1.2)
    ctx.restore()
    s1, d1, e1 = Ln("ingr", 1); s2 = Ln("ingr", 2)[0]
    draw_batata(ctx, X_BAT, FLOOR + 10, t, 0.62, 'proud', jump=abs(math.sin(t * 5)) * 20, flex=0.5 + 0.5 * math.sin(t * 4), shine=0.6)
    pp = back_out(clamp((t - (s1 - 0.5)) / 0.4)) if t > s1 - 0.5 else 0
    if pp > 0:
        draw_brocolis(ctx, 380, FLOOR + 10, t, 0.62 * pp, 'proud' if t < e1 else 'happy', talk=speaking("ingr", t, "brocolis"),
                      jump=abs(math.sin(t * 7)) * 30 if s1 < t < e1 else 0)
    draw_ovinho(ctx, HOST_O - 60, FLOOR, t, 'happy', jump=abs(math.sin(t * 5)) * 20)
    draw_canela(ctx, HOST_C + 30, FLOOR, t, 'smug' if t > s2 else 'diva', talk=speaking("ingr", t, "canela"),
                pose='point' if t > s2 else 'hip')
    draw_dialogue(ctx, "ingr", t)

def s_cut(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 1", "Lave e corte em gomos, com casca")
    n0, nd, ne = Ln("cut", 0); s1, d1, e1 = Ln("cut", 1); s2, d2, e2 = Ln("cut", 2)
    np_ = narr_progress("cut", t)
    wash = clamp((np_ - 0.02) / 0.25); chop = clamp((np_ - 0.3) / 0.6)
    props_on(ctx)
    board(ctx, 540, 880)
    if chop <= 0:
        for k in range(2):
            sweet_potato(ctx, 430 + k * 220, 830 - abs(math.sin(t * 6 + k)) * 10, 1.0, 0.1 * math.sin(t * 3 + k))
        if wash > 0:   # gotinhas de água
            for k in range(10):
                ph = (t * 2 + k / 10) % 1
                ctx.arc(400 + k * 30, 700 + ph * 120, 6, 0, 2 * math.pi); ctx.set_source_rgba(*hexc('5ab8ff'), 0.8 * (1 - ph)); ctx.fill()
    else:
        nw = int(chop * 8)
        for k in range(8):
            if k < nw: wedge(ctx, 340 + k * 56, 850 - abs(math.sin(t * 6 + k)) * 6, 0.9, rot=(k % 2) * 3.14)
        if nw < 8:
            sweet_potato(ctx, 340 + nw * 56 + 80, 830, 0.9 * (1 - chop * 0.6))
            ph = (t * 3) % 1; knife(ctx, 340 + nw * 56 + 60, 700 + 90 * math.sin(ph * math.pi), 0.0)
    ctx.restore()
    if chop > 0 and t < s1: counter(ctx, max(1, int(chop * 8)), 8, "GOMOS", (t - n0 - nd * 0.3) * 2)
    elif wash > 0 and t < s1: counter(ctx, 1, 0, "LAVE BEM", (t - n0) * 2)
    abs_on = clamp((t - s1 - 0.4) / 0.5)
    draw_batata(ctx, X_BAT, FLOOR + 10, t, 0.62, 'proud' if t < s1 else 'shock' if t < s1 + 0.6 else 'proud',
                talk=speaking("cut", t, "batata"), abs_=abs_on, flex=1 if t > s1 else 0.4 + 0.3 * math.sin(t * 5), shine=abs_on,
                jump=abs(math.sin(t * 9)) * 60 if s1 < t < e1 else abs(math.sin(t * 4)) * 10)
    # Ovinho desenha um tanquinho de caneta em si mesmo
    ov_draw = t > s2 - 0.2
    draw_ovinho(ctx, HOST_O, FLOOR, t, 'happy' if not ov_draw else 'shock', talk=speaking("cut", t, "ovinho"),
                jump=abs(math.sin(t * 8)) * 50 if ov_draw else 0, wave_arm=ov_draw)
    if ov_draw:
        q = clamp((t - s2) / 0.8)
        ctx.save(); ctx.set_source_rgba(*INK, 0.8); ctx.set_line_width(5)
        jy = abs(math.sin(t * 8)) * 50
        for r in range(int(3 * q)):
            for sd in (-1, 1):
                rrect(ctx, HOST_O + sd * 26 - 20, FLOOR - 230 + r * 40 - jy, 40, 32, 10); ctx.stroke()
        ctx.restore()
        if t > e2: badge(ctx, HOST_O + 40, FLOOR - 470, "DE CANETA!", (t - e2) * 2, hexc('ffd84d'))
    draw_canela(ctx, HOST_C, FLOOR, t, 'laugh' if t > s2 else 'diva', pose='hip')
    draw_dialogue(ctx, "cut", t)

def s_season(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 2", "Azeite + sal + páprica + alecrim")
    n0, nd, ne = Ln("season", 0); s1, d1, e1 = Ln("season", 1); s2, d2, e2 = Ln("season", 2)
    np_ = narr_progress("season", t)
    items = [clamp((np_ - (0.18 + k * 0.17)) / 0.15) for k in range(4)]
    stir = clamp((np_ - 0.85) / 0.15) > 0 or t > ne
    props_on(ctx)
    bowl_lvl(ctx, 540, 860, hexc('f59a3a'), 0)
    for i in range(8):
        wx = 440 + (i % 4) * 66; wy = 800 + (i // 4) * 26 + (math.sin(t * 12 + i) * 8 if stir else 0)
        wedge(ctx, wx, wy, 0.75, rot=(i % 2) * 3.14 + (0.3 * math.sin(t * 10 + i) if stir else 0),
              oil=items[0], paprika=items[2], herbs=items[3], seed=i)
    if 0 < items[0] < 1:
        bottle(ctx, 760, 640, -1.6 * math.sin(clamp(items[0] / 0.3) * math.pi / 2), col=hexc('c9d84a'), label="AZEITE")
        if items[0] > 0.3: stream(ctx, 690, 640, 560, 780, hexc('d8c84a'), 8)
    if 0 < items[1] < 1:
        ctx.save(); ctx.translate(560, 640 + 10 * math.sin(t * 40)); ctx.rotate(2.6)
        rrect(ctx, -30, -50, 60, 100, 16); fill_stroke(ctx, (1, 1, 1), 5); text_c(ctx, "SAL", 0, 25, 22, BLUE); ctx.restore()
        powder(ctx, t, n0 + nd * 0.35, n0 + nd * 0.5, (560, 640), (540, 800), n=30, seed=1, spread=60)
    if 0 < items[2] < 1:
        ctx.save(); ctx.translate(560, 640 + 10 * math.sin(t * 40)); ctx.rotate(2.6)
        rrect(ctx, -26, -50, 52, 100, 12); fill_stroke(ctx, hexc('b8321e'), 5); ctx.restore()
        powder(ctx, t, n0 + nd * 0.52, n0 + nd * 0.67, (560, 640), (540, 800), n=40, seed=2, spread=70)
    if 0 < items[3] < 1:
        x, y = hop(items[3], (1150, 700), (560, 790), 200); rosemary(ctx, x, y, 1.0, items[3] * 6)
    if stir: whisk(ctx, 540, 800, t)
    ctx.restore()
    lab = ["1 COLHER DE AZEITE", "SAL", "PÁPRICA DEFUMADA", "ALECRIM"]
    cur = max([k for k in range(4) if items[k] > 0] or [-1])
    if cur >= 0 and t < s1: counter(ctx, 1, 0, lab[cur], (t - n0 - nd * (0.18 + cur * 0.17)) * 2)
    draw_batata(ctx, X_BAT, FLOOR + 10, t, 0.62, 'proud', talk=speaking("season", t, "batata"), abs_=1,
                flex=0.5 + 0.5 * math.sin(t * 6), shine=1 if t > s1 else 0.6, jump=abs(math.sin(t * 6)) * 30 if t > s1 else 8)
    sad = t > s2 + d2 * 0.55
    if s1 < t < e1 + 0.3:
        for k in range(6):   # holofote de palco
            a = 0.5 + 0.5 * math.sin(t * 8 + k)
            sparkle(ctx, X_BAT + 140 * math.cos(k + t * 2), FLOOR - 300 + 120 * math.sin(k + t * 2), 20 * a + 6, a)
    draw_ovinho(ctx, HOST_O + (80 * ease_out((t - e2) / 0.5) if t > e2 else 0), FLOOR, t, 'happy' if not sad else 'scared',
                wave_arm=t > e2, jump=abs(math.sin(t * 5)) * 20)
    hope = s2 - 0.2 < t < s2 + d2 * 0.55
    draw_canela(ctx, HOST_C - (120 * ease_out((t - s2 + 0.2) / 0.5) if hope else 0), FLOOR, t,
                'diva' if hope else ('shout' if sad and t < e2 else 'smug'), talk=speaking("season", t, "canela"),
                pose='shake' if hope else 'hip', shake=1 if hope else 0)
    if sad:   # todo mundo balança a cabeça "não"
        for k, x in enumerate((HOST_O, X_BAT)):
            badge(ctx, x, FLOOR - 520 - k * 10, "NÃO!", (t - s2 - d2 * 0.55) * 3, hexc('ff8f8f'))
    draw_dialogue(ctx, "season", t)

def s_air(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 3", "200 °C por 25 min. Chacoalhe na metade")
    n0, nd, ne = Ln("air", 0); s1, d1, e1 = Ln("air", 1); s2, d2, e2 = Ln("air", 2)
    np_ = narr_progress("air", t)
    pre = clamp((np_ - 0.05) / 0.2)
    if t < s1: mins = 25.0
    elif t < s2: mins = 25 - 12.5 * clamp((t - s1) / (s2 - s1))
    elif t < e2: mins = 12.5
    else: mins = max(0, 12.5 - 12.5 * clamp((t - e2) / max(0.5, T - e2 - 0.6)))
    shaking = s2 - 0.1 < t < e2 + 0.4
    out = 1 if (0.2 < np_ < 0.5) or shaking else 0
    cooked = clamp((25 - mins) / 25)
    timer = f"{int(mins):02d}:{int((mins % 1) * 60):02d}"
    props_on(ctx)
    ctx.save(); ctx.translate(540, 960); ctx.scale(0.95, 0.95)
    airfryer(ctx, 0, 0, t, basket_out=out, temp="200°", timer=timer, on=pre > 0.5, shake=1 if shaking else 0)
    ctx.restore()
    if out:
        for i in range(10):
            wedge(ctx, 420 + (i % 5) * 60, 880 + 50 * out + (i // 5) * 22 - (abs(math.sin(t * 14 + i)) * 40 if shaking else 0),
                  0.62, cooked, rot=(i % 2) * 3.14, herbs=1, paprika=1, seed=i)
    if pre > 0.5 and not shaking: steam(ctx, 540, 520, t, 3, 0.4)
    ctx.restore()
    if np_ < 0.25 and pre > 0: counter(ctx, 1, 0, "PREAQUECER 200 °C", (t - n0) * 2)
    elif 0.25 <= np_ and t < s2: counter(ctx, 1, 0, timer, (t - n0 - nd * 0.25) * 2)
    if np_ > 0.8 and t < s1: badge(ctx, 540, 1130, "NÃO AMONTOE!", (t - n0 - nd * 0.8) * 2, hexc('ffd84d'))
    if shaking:
        q = back_out(clamp((t - s2) / 0.3))
        ctx.save(); ctx.translate(540, 560); ctx.scale(q, q); ctx.rotate(math.sin(t * 30) * 0.05)
        text_c(ctx, "CHACOALHA!", 0, 0, 110, RED, outline=(1, 1, 1), ow=20); ctx.restore()
    dance = t > s2 - 0.1
    draw_batata(ctx, 640, FLOOR + 10, t, 0.55, 'proud', talk=speaking("air", t, "batata"), towel=True, tan=cooked, abs_=1,
                shake=1 if shaking else 0, jump=abs(math.sin(t * 8)) * 50 if dance else 0, flex=0.6 + 0.4 * math.sin(t * 7) if dance else 0.2)
    if s1 < t < s2: steam(ctx, 640, FLOOR - 420, t, 3, 0.6)
    draw_brocolis(ctx, 340, FLOOR + 10, t, 0.55, 'shock' if shaking else 'happy', talk=speaking("air", t, "brocolis"),
                  jump=abs(math.sin(t * 9 + 1)) * 50 if dance else 0, shake=1 if shaking else 0)
    draw_ovinho(ctx, HOST_O - 60, FLOOR, t, 'shock' if shaking else 'happy', shake=1 if shaking else 0,
                jump=abs(math.sin(t * 10)) * 60 if dance else 0, wave_arm=dance, fan=s1 < t < s2)
    draw_canela(ctx, HOST_C + 40, FLOOR, t, 'laugh' if dance else 'diva', pose='shake' if dance else 'hip',
                jump=abs(math.sin(t * 7 + 2)) * 40 if dance else 0, talk=False)
    draw_dialogue(ctx, "air", t)

def s_end(ctx, t, T):
    draw_bg(ctx, t)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 320); ctx.scale(p, p); ctx.rotate(-0.04)
    text_c(ctx, "RECEITA PRONTA!", 0, 0, 104, RED, outline=(1, 1, 1), ow=24)
    q = back_out(clamp((t - 0.5) / 0.5)); ctx.scale(q, q)
    text_c(ctx, "Batata-doce rústica", 0, 100, 66, hexc('a4455a'), outline=(1, 1, 1), ow=18)
    text_c(ctx, "para sua festa", 0, 172, 54, GREEN, outline=(1, 1, 1), ow=16); ctx.restore()
    s0, d0, e0 = Ln("end", 0); s1, d1, e1 = Ln("end", 1); s2 = Ln("end", 2)[0]
    props_on(ctx)
    ellipse(ctx, 540, 880, 300, 64); fill_stroke(ctx, (1, 1, 1), 6)
    rnd = random.Random(9)
    for i in range(14):
        qq = back_out(clamp((t - 0.2 - i * 0.05) / 0.3))
        if qq <= 0: continue
        wedge(ctx, 540 + rnd.uniform(-210, 210), 860 + rnd.uniform(-26, 16) - (1 - qq) * 300 - abs(math.sin(t * 6 + i)) * 5,
              0.75, 1, rot=rnd.uniform(-0.4, 0.4) + (i % 2) * 3.14, herbs=1, paprika=1, seed=i)
    rosemary(ctx, 640, 830, 0.8, 1.3)
    for i in range(8):
        a = 0.5 + 0.5 * math.sin(t * 6 + i * 1.3); ang = i / 8 * 2 * math.pi
        sparkle(ctx, 540 + 330 * math.cos(ang), 820 + 160 * math.sin(ang), 24 * a + 8, a)
    steam(ctx, 540, 720, t, 2, 0.4)
    ctx.restore()
    hug = t > s1 - 0.1
    hx = ease_out((t - s1 + 0.1) / 0.6) if hug else 0
    draw_batata(ctx, X_BAT - 40 * hx, FLOOR + 10, t, 0.62, 'proud', talk=speaking("end", t, "batata"), tan=1, abs_=1, shine=1,
                flex=0.5 + 0.5 * math.sin(t * 6) if t < e0 else 0.2, jump=abs(math.sin(t * 5)) * 30)
    draw_cenoura(ctx, lerp(820, 720, hx), FLOOR + 10, t, 0.58, 'happy_closed' if hug else 'smug', talk=speaking("end", t, "cenoura"),
                 shades=1 - hx, rot=-0.15 * hx, jump=abs(math.sin(t * 5 + 1)) * 20)
    draw_brocolis(ctx, 330, FLOOR + 10, t, 0.5, 'happy', jump=abs(math.sin(t * 6 + 2)) * 40)
    draw_ovinho(ctx, HOST_O - 80, FLOOR, t, 'happy', talk=speaking("end", t, "ovinho"), jump=abs(math.sin(t * 5)) * 50, wave_arm=True)
    draw_canela(ctx, HOST_C + 60, FLOOR, t, 'laugh', pose='kiss' if t > s2 else 'hip', jump=abs(math.sin(t * 5 + 1)) * 30)
    if hug:
        for k in range(6):
            ph = (t * 1.2 + k / 6) % 1
            star(ctx, 640 + math.sin(k * 2 + t) * 90, FLOOR - 420 - ph * 220, 18 * (1 - ph) + 5, hexc('ff7fb6'))
    draw_dialogue(ctx, "end", t)

SCENE_FUNCS = {"intro": s_intro, "ingr": s_ingr, "cut": s_cut, "season": s_season, "air": s_air, "end": s_end}

def sfx_events(Ln, starts, T):
    ev = [dict(sfx="pop", t=max(0, starts[n] - 0.12), gain=0.5) for n in ORDER[1:]]
    ev.append(dict(sfx="sparkle", t=Ln("intro", 1)[0] - 0.5, gain=0.6))
    ev.append(dict(sfx="sparkle", t=Ln("intro", 4)[0] - 0.4, gain=0.6))
    n0, nd, _ = Ln("ingr", 0)
    ev += [dict(sfx="pop", t=n0 + nd * (i / 5 * 0.9), gain=0.35) for i in range(5)]
    n0, nd, _ = Ln("cut", 0)
    ev.append(dict(sfx="chop", t=n0 + nd * 0.3, gain=0.6, maxlen=nd * 0.6))
    ev.append(dict(sfx="sparkle", t=Ln("cut", 1)[0] + 0.4, gain=0.7))
    n0, nd, _ = Ln("season", 0)
    ev += [dict(sfx="plop", t=n0 + nd * (0.18 + k * 0.17 + 0.1), gain=0.4, kind="peak") for k in range(4)]
    ev.append(dict(sfx="trip", t=Ln("season", 2)[0] + Ln("season", 2)[1] * 0.55, gain=0.4))
    n0, nd, _ = Ln("air", 0)
    ev.append(dict(sfx="sizzle", t=n0 + nd * 0.5, gain=0.15, kind="bed", dur=T["air"] - nd * 0.5 - 0.6))
    ev.append(dict(sfx="trip", t=Ln("air", 2)[0], gain=0.6))
    ev.append(dict(sfx="sparkle", t=starts["end"] + 0.2, gain=0.5))
    ev.append(dict(sfx="sparkle", t=Ln("end", 1)[0], gain=0.5))
    return ev
