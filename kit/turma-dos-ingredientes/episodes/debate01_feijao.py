"""DEBATE 01 — Família Gargalhada (2D): "Feijão vai por cima ou por baixo do arroz?"
Polêmica de COSTUME com comédia (sem grupos, sem pessoas reais). Termina pedindo o voto nos comentários."""
import math, random, os
if "draw_doll" in globals():
    _p1 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodes", "piada01_pombo.py")
    exec(compile(open(_p1, encoding="utf-8").read(), _p1, "exec"), globals())   # elenco + sala + legendas

TITLE = "Feijão por cima ou por baixo?"
TOP_BANNER = "FEIJÃO VAI POR CIMA OU POR BAIXO?"
ORDER = ["briga", "end"]
PAD = 0.5
MUSIC_FIT = False
SCRIPT = {
    "briga": [("nena", "Almoço na mesa! Arroz embaixo, feijão por cima, do jeito certo!", 0.15),
              ("beto", "POR CIMA?! Feijão vai EMBAIXO, Nena! Senão o arroz se afoga!", 0.1),
              ("nena", "Afoga nada! Arroz gosta de um caldinho, Beto!", 0.1),
              ("tico", "Gente... eu coloco o feijão do ladinho. Separado.", 0.3),
              ("beto", "SEPARADO?!", 0.1),
              ("nena", "Beto... esse menino não é da nossa família!", 0.1)],
    "end":   [("tico", "Comenta aí: em cima, embaixo ou separado? E segue o canal!", 0.4)],
}
NAMES = {"tico": "TICO", "beto": "VÔ BETO", "nena": "VÓ NENA"}
TABLE_Y = 1390

def plate(ctx, x, y, s, mode, t=0.0):
    """prato visto de cima-lado: 'cima' (feijão sobre o arroz), 'baixo' (arroz sobre o feijão), 'lado' (separados)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 150, 58); fill_stroke(ctx, (1, 1, 1), 7)
    ellipse(ctx, 0, -4, 112, 40); ctx.set_source_rgb(*hexc('eef3f7')); ctx.fill()
    RICE, BEAN, CALDO = (1, 1, 0.97), hexc('5a2e1c'), hexc('7a3f24')
    def rice(cx, cy, rx, ry):
        ellipse(ctx, cx, cy, rx, ry); fill_stroke(ctx, RICE, 4)
        rnd = random.Random(int(cx * 7 + cy)); ctx.set_source_rgba(0.85, 0.85, 0.8, 1)
        for _ in range(18): ellipse(ctx, cx + rnd.uniform(-rx * .7, rx * .7), cy + rnd.uniform(-ry * .5, ry * .4), 6, 2.5); ctx.fill()
    def beans(cx, cy, rx, ry):
        ellipse(ctx, cx, cy, rx, ry); fill_stroke(ctx, CALDO, 4)
        rnd = random.Random(int(cx * 3 + cy))
        for _ in range(14):
            ellipse(ctx, cx + rnd.uniform(-rx * .7, rx * .7), cy + rnd.uniform(-ry * .5, ry * .4), 9, 6); ctx.set_source_rgb(*BEAN); ctx.fill()
    if mode == "cima":
        rice(0, -14, 95, 34); beans(0, -30, 70, 22)
        ctx.set_source_rgba(*CALDO, 0.9)
        for k in (-40, 10, 45): ctx.move_to(k, -20); ctx.curve_to(k + 4, -6, k - 4, 4, k, 14); ctx.set_line_width(10); ctx.stroke()
    elif mode == "baixo":
        beans(0, -8, 100, 30); rice(0, -34, 66, 30)
    else:
        rice(-52, -12, 58, 30); beans(60, -10, 50, 24)
        ctx.set_source_rgb(*hexc('e0322b')); ctx.set_line_width(5); ctx.set_dash([10, 8]); ctx.move_to(4, -46); ctx.line_to(4, 26); ctx.stroke(); ctx.set_dash([])
    ctx.restore()

def plate_card(ctx, t, t0, mode, label, col, x=540, y=470):
    if t < t0: return
    q = back_out(clamp((t - t0) / 0.35))
    ctx.save(); ctx.translate(x, y); ctx.scale(q, q); ctx.rotate(0.03 * math.sin(t * 3))
    rrect(ctx, -250, -150, 500, 300, 40); fill_stroke(ctx, (1, 1, 1), 7)
    plate(ctx, 0, 10, 1.45, mode, t)
    font(ctx, 50); w_ = ctx.text_extents(label).x_advance + 60
    rrect(ctx, -w_ / 2, 108, w_, 76, 38); fill_stroke(ctx, col, 6)
    text_c(ctx, label, 0, 164, 50, (1, 1, 1)); ctx.restore()

def draw_table(ctx, t, plates=True):
    ctx.rectangle(0, TABLE_Y, W, H - TABLE_Y); ctx.set_source_rgb(*hexc('e0322b')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.9)
    for i in range(0, W, 60):   # toalha xadrez
        for j in range(0, H - TABLE_Y, 60):
            if (i // 60 + j // 60) % 2 == 0: ctx.rectangle(i, TABLE_Y + j, 60, 60); ctx.fill()
    ctx.rectangle(0, TABLE_Y - 14, W, 22); ctx.set_source_rgb(*hexc('b9784a')); ctx.fill()

def s_briga(ctx, t, T):
    draw_room(ctx, t)
    L = [Ln("briga", i) for i in range(6)]
    sp = lambda who: speaking("briga", t, who)
    fight = L[1][0] < t < L[2][2] + 0.2
    # Paçoca assustado debaixo da mesa (aparece entre as pernas)
    # Vô Beto
    bexp = clamp((t - L[1][0]) / 0.3) * (1 if t < L[1][2] + 0.3 else 0)
    bmood = "angry" if fight else ("shock" if t > L[4][0] - 0.1 else "happy")
    draw_doll(ctx, BETO, 790, FLOOR, t, s=1.42, mood=bmood, talk=sp("beto"),
              armL="up" if L[1][0] < t < L[1][2] else ("face" if t > L[4][0] else "hip"),
              armR="up" if L[1][0] < t < L[1][2] else ("face" if t > L[4][0] else "talk"),
              explode=bexp, look=(-0.6, 0), jump=50 * abs(math.sin(t * 9)) if L[4][0] < t < L[4][2] + 0.4 else 0)
    # Vó Nena entra com o prato no alto
    ni = ease_out(clamp(t / 0.5))
    nmood = "happy" if t < L[1][0] else ("angry" if t < L[3][0] else ("scared" if t > L[5][0] - 0.1 else "sly"))
    hold = (lambda c, hx, hy: plate(c, hx, hy - 20, 0.55, "cima")) if t < L[2][2] else None
    draw_doll(ctx, NENA, lerp(-250, 300, ni), FLOOR, t, s=1.32, mood=nmood, talk=sp("nena"), walk=1 - ni,
              armL="hip" if t < L[3][0] else "face", armR="up" if t < L[2][2] else ("face" if t > L[5][0] else "talk"),
              hold=hold, look=(0.7, 0), tears=clamp((t - L[5][0]) / 0.4) * 0.6 if t > L[5][0] else 0)
    # Tico surge no meio, tímido
    ti = ease_out(clamp((t - L[3][0] + 0.5) / 0.5)) if t > L[3][0] - 0.5 else 0
    if ti > 0:
        draw_doll(ctx, TICO, 545, FLOOR + (1 - ti) * 600, t, s=1.1, mood="closed" if t < L[3][2] else "scared",
                  talk=sp("tico"), armL="face" if t < L[3][2] else "front", armR="talk", bounce=0.4)
    draw_table(ctx, t)
    # pratos na mesa
    plate(ctx, 300, TABLE_Y + 60, 0.7, "cima"); plate(ctx, 790, TABLE_Y + 60, 0.7, "baixo")
    if ti > 0: plate(ctx, 545, TABLE_Y + 120, 0.7 * ti, "lado")
    # cartões gigantes com cada lado da briga
    if t < L[1][0]: plate_card(ctx, t, 0.1, "cima", "POR CIMA", hexc('8a5ad6'))
    elif t < L[3][0]:
        plate_card(ctx, t, L[1][0], "baixo", "POR BAIXO", hexc('2f6fd6'))
        if fight:
            pop_badge(ctx, W / 2, 770, "O ARROZ SE AFOGA!", (t - L[1][0] - 1.2) * 1.5, hexc('7fd3ff'), 50)
    else:
        plate_card(ctx, t, L[3][0], "lado", "SEPARADO?!", hexc('e0322b'))
    if t > L[5][0]:
        pop_badge(ctx, W / 2, 770, "EXPULSO DA FAMÍLIA!", (t - L[5][0] - 0.6) * 1.5, hexc('ffd84d'), 50)
    subtitle(ctx, "briga", t)

def vote_card(ctx, t, t0, x, label, mode, col):
    if t < t0: return
    q = back_out(clamp((t - t0) / 0.3))
    ctx.save(); ctx.translate(x, 560); ctx.scale(q, q); ctx.rotate(0.04 * math.sin(t * 4 + x))
    rrect(ctx, -160, -150, 320, 330, 34); fill_stroke(ctx, (1, 1, 1), 7)
    plate(ctx, 0, -40, 0.95, mode)
    rrect(ctx, -140, 60, 280, 90, 30); fill_stroke(ctx, col, 5)
    text_c(ctx, label, 0, 120, 42, (1, 1, 1)); ctx.restore()

def s_end(ctx, t, T):
    draw_room(ctx, t)
    draw_doll(ctx, NENA, 220, FLOOR, t, s=1.15, mood="sly", armL="hip", armR="up", jump=15 * abs(math.sin(t * 5)))
    draw_doll(ctx, TICO, 545, FLOOR, t, s=1.05, mood="laugh", talk=speaking("end", t, "tico"), armL="wave", armR="up",
              jump=25 * abs(math.sin(t * 7)))
    draw_doll(ctx, BETO, 870, FLOOR, t, s=1.25, mood="angry", armL="hip", armR="up", jump=15 * abs(math.sin(t * 5 + 1)))
    draw_table(ctx, t)
    vote_card(ctx, t, 0.1, 190, "EM CIMA", "cima", hexc('8a5ad6'))
    vote_card(ctx, t, 0.35, 540, "SEPARADO", "lado", hexc('e0322b'))
    vote_card(ctx, t, 0.6, 890, "EMBAIXO", "baixo", hexc('2f6fd6'))
    q = back_out(clamp((t - 0.9) / 0.4))
    ctx.save(); ctx.translate(W / 2, 270); ctx.scale(q, q); ctx.rotate(-0.03)
    text_c(ctx, "VOTA NOS COMENTÁRIOS!", 0, 0, 72, hexc('e0322b'), outline=(1, 1, 1), ow=18); ctx.restore()
    font(ctx, 40); w_ = ctx.text_extents("@focusanimation1124").x_advance + 50
    rrect(ctx, W / 2 - w_ / 2, 1450, w_, 64, 32); fill_stroke(ctx, hexc('ff5d8f'), 5)
    text_c(ctx, "@focusanimation1124", W / 2, 1495, 40, (1, 1, 1))
    subtitle(ctx, "end", t)

SCENE_FUNCS = {"briga": s_briga, "end": s_end}

def sfx_events(Ln, starts, T):
    return [dict(sfx="pop", t=0.1, gain=0.5), dict(sfx="trip", t=Ln("briga", 1)[0], gain=0.6),
            dict(sfx="pop", t=Ln("briga", 3)[0], gain=0.6), dict(sfx="trip", t=Ln("briga", 4)[0], gain=0.6),
            dict(sfx="sparkle", t=starts["end"] + 0.1, gain=0.5), dict(sfx="pop", t=starts["end"] + 0.35, gain=0.4),
            dict(sfx="pop", t=starts["end"] + 0.6, gain=0.4)]
