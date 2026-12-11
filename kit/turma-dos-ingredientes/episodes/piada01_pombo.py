"""PIADA 01 — Família Gargalhada (2D): "A internet do Vô era um pombo".
Elenco: Vô Beto, Vó Nena, Tico e o cachorro Paçoca (scripts/cast_familia.py). ~20 s, gancho no 1º segundo."""
import math, random, os
if "draw_doll" in globals():
    _cf = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts", "cast_familia.py")
    exec(compile(open(_cf, encoding="utf-8").read(), _cf, "exec"), globals())

TITLE = "A internet do Vô"
TOP_BANNER = "COMO ERA A INTERNET DO VÔ?"
ORDER = ["piada", "end"]
PAD = 0.5
SCRIPT = {
    "piada": [("tico", "Vô! No seu tempo a internet era muito lenta?", 0.2),
              ("beto", "Internet? No meu tempo a gente mandava recado por POMBO!", 0.15),
              ("tico", "Sério?! E demorava muito?", 0.15),
              ("beto", "Demorava nada! O problema é que o pombo ficava três dias... \"digitando\".", 0.2),
              ("nena", "E quando chegava, visualizava e não respondia. Igualzinho você, Beto!", 0.35),
              ("beto", "NENA!", 0.15)],
    "end":   [("tico", "Segue o canal, que sempre tem piada nova!", 0.6)],
}
NAMES = {"tico": "TICO", "beto": "VÔ BETO", "nena": "VÓ NENA"}
FLOOR = 1510

def NAME_COL(who):
    return {"tico": hexc('e0322b'), "beto": hexc('2f6fd6'), "nena": hexc('8a5ad6')}.get(who, GOLD)

# ------------------------------------------------------------ cenário: sala da família
def draw_room(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hexc('ffe9c7')); g.add_color_stop_rgb(1, *hexc('ffd9a8'))
    ctx.set_source(g); ctx.paint()
    # papel de parede com bolinhas
    ctx.set_source_rgba(*hexc('f7c98a'), 0.5)
    for i in range(12):
        for j in range(18):
            ctx.arc(45 + i * 90 + (j % 2) * 45, 60 + j * 85, 9, 0, 2 * math.pi); ctx.fill()
    # janela com céu e nuvens
    ctx.save(); ctx.translate(-80, 0)
    rrect(ctx, 600, 330, 400, 420, 18); fill_stroke(ctx, hexc('bfe6ff'), 10)
    for k in range(2):
        cx = 650 + ((t * 25 + k * 220) % 460); cy = 430 + k * 110
        for dx, r in ((0, 30), (32, 38), (66, 28)): ctx.arc(cx + dx, cy, r, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.move_to(800, 330); ctx.line_to(800, 750); ctx.move_to(600, 540); ctx.line_to(1000, 540); ctx.stroke()
    rrect(ctx, 575, 740, 450, 34, 10); fill_stroke(ctx, hexc('b9784a'), 7)   # parapeito
    ctx.restore()
    # quadro torto da família
    ctx.save(); ctx.translate(250, 520); ctx.rotate(-0.06 + 0.01 * math.sin(t))
    rrect(ctx, -120, -100, 240, 190, 10); fill_stroke(ctx, hexc('c9873e'), 9)
    rrect(ctx, -96, -76, 192, 142, 6); ctx.set_source_rgb(*hexc('9fd6a0')); ctx.fill()
    text_c(ctx, "LAR", 0, 10, 54, hexc('2f8f5b')); ctx.restore()
    # luminária
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.move_to(990, 0); ctx.line_to(990, 560); ctx.stroke()
    ctx.new_path(); ctx.move_to(930, 630); ctx.line_to(1050, 630); ctx.line_to(1020, 560); ctx.line_to(960, 560); ctx.close_path(); fill_stroke(ctx, hexc('ff8f6b'), 6)
    # piso de madeira
    ctx.rectangle(0, FLOOR - 40, W, H - FLOOR + 40); ctx.set_source_rgb(*hexc('c98a55')); ctx.fill()
    ctx.set_source_rgba(*hexc('a86c3c'), 0.8); ctx.set_line_width(4)
    for k in range(9): ctx.move_to(0, FLOOR - 40 + k * 55); ctx.line_to(W, FLOOR - 40 + k * 55); ctx.stroke()
    ctx.rectangle(0, FLOOR - 52, W, 16); ctx.set_source_rgb(*hexc('8a5a2a')); ctx.fill()   # rodapé
    # poltrona do vô
    rrect(ctx, 120, FLOOR - 330, 330, 260, 60); fill_stroke(ctx, hexc('2f8f5b'), 8)
    rrect(ctx, 90, FLOOR - 200, 390, 150, 50); fill_stroke(ctx, hexc('3aa36a'), 8)

def wrapc(ctx, text, maxw):
    out, cur = [], ""
    for w_ in text.split():
        tt = (cur + " " + w_).strip()
        if ctx.text_extents(tt).x_advance > maxw and cur: out.append(cur); cur = w_
        else: cur = tt
    return out + [cur]

def subtitle(ctx, scene, t):
    for l in TIM[scene]["lines"]:
        if l["start"] - 0.05 <= t <= l["start"] + l["dur"] + 0.2:
            who = l["who"]; p = clamp((t - l["start"]) / 0.15)
            font(ctx, 54); lines = wrapc(ctx, l["text"], 920); lh = 66; top = 1650
            ctx.save(); q = back_out(clamp(p)); ctx.translate(W / 2, top); ctx.scale(q, q); ctx.translate(-W / 2, -top)
            bw = max(ctx.text_extents(s_).x_advance for s_ in lines) + 70; bh = lh * len(lines) + 46
            rrect(ctx, W / 2 - bw / 2, top, bw, bh, 30); ctx.set_source_rgba(0.08, 0.05, 0.03, 0.78); ctx.fill()
            nm = NAMES[who]; font(ctx, 34); nw = ctx.text_extents(nm).x_advance + 40
            rrect(ctx, W / 2 - nw / 2, top - 32, nw, 54, 27); fill_stroke(ctx, NAME_COL(who), 4)
            text_c(ctx, nm, W / 2, top + 7, 34, (1, 1, 1))
            for i, s_ in enumerate(lines):
                text_c(ctx, s_, W / 2, top + 48 + lh * 0.75 + i * lh, 54, (1, 1, 1), outline=(0.08, 0.05, 0.03), ow=8)
            ctx.restore()

def pop_badge(ctx, x, y, text, p, col, size=60):
    if p <= 0: return
    q = back_out(clamp(p / 0.3))
    ctx.save(); ctx.translate(x, y); ctx.scale(q, q); ctx.rotate(-0.06)
    font(ctx, size); w_ = ctx.text_extents(text).x_advance + 60
    rrect(ctx, -w_ / 2, -size, w_, size * 1.6, 40); fill_stroke(ctx, col, 6)
    text_c(ctx, text, 0, size * 0.32, size, INK); ctx.restore()

# ------------------------------------------------------------ cenas
def s_piada(ctx, t, T):
    draw_room(ctx, t)
    L = [Ln("piada", i) for i in range(6)]
    sp = lambda who: speaking("piada", t, who)
    # gancho visual: pergunta pulando na tela
    if t < L[1][0]:
        q = back_out(clamp(t / 0.4))
        ctx.save(); ctx.translate(W / 2, 470); ctx.scale(q, q); ctx.rotate(-0.04)
        text_c(ctx, "???", 0, 0, 150, hexc('e0322b'), outline=(1, 1, 1), ow=22); ctx.restore()
    # Pombo no parapeito: aparece no "digitando" e fica até o fim
    pt = L[3][0] + L[3][1] * 0.55
    if t > pt - 0.6:
        k = ease_out(clamp((t - pt + 0.6) / 0.6))
        draw_pombo(ctx, lerp(1250, 965, k), lerp(380, 566, k), t, 1.15, typing=t > pt, fly=1 - k, bub_dx=-170)
        if t > pt: pop_badge(ctx, 400, 300, "3 DIAS DIGITANDO...", (t - pt) * 1.4, hexc('ffd84d'), 52)
    # Vô Beto (centro-direita)
    bmood = "shock" if L[4][2] - 0.1 < t else ("angry" if L[3][0] < t < L[3][2] else ("happy" if t < L[1][0] else "sly"))
    expl = clamp((t - L[5][0] + 0.1) / 0.3) if t > L[5][0] - 0.1 else 0
    draw_doll(ctx, BETO, 610 if t < L[4][0] else lerp(610, 560, ease_out(clamp((t - L[4][0]) / 0.5))), FLOOR, t, s=1.42,
              mood=bmood, talk=sp("beto"), armL="up" if L[1][0] < t < L[1][2] else ("hip" if bmood == "angry" else "talk"),
              armR="up" if L[1][0] < t < L[1][2] else ("front" if L[3][0] < t < L[3][2] else "talk"),
              jump=40 * abs(math.sin(t * 8)) if L[1][0] < t < L[1][0] + 0.6 else 0, explode=expl, look=(-0.6, 0))
    # Tico (esquerda) entra correndo
    ti = ease_out(clamp(t / 0.5))
    tmood = "shock" if L[2][0] < t < L[2][2] + 0.2 else ("laugh" if t > L[4][2] - 0.3 else "happy")
    draw_doll(ctx, TICO, lerp(-200, 190, ti), FLOOR, t, s=1.22, mood=tmood, talk=sp("tico"),
              armL="wave" if t < L[0][2] else ("face" if tmood == "shock" else ("dance" if tmood == "laugh" else "rest")),
              armR="wave" if t < L[0][2] else ("face" if tmood == "shock" else ("dance" if tmood == "laugh" else "talk")),
              walk=1 - ti, jump=30 * abs(math.sin(t * 10)) if tmood == "laugh" else 0, look=(0.7, 0))
    # Vó Nena entra pela direita com o comentário fatal
    ni = ease_out(clamp((t - L[4][0] + 0.7) / 0.6)) if t > L[4][0] - 0.7 else 0
    if ni > 0:
        draw_doll(ctx, NENA, lerp(W + 220, 890, ni), FLOOR, t, s=1.32, mood="sly" if t < L[4][2] else "laugh",
                  talk=sp("nena"), armL="hip", armR="talk" if t < L[4][2] else "heart", walk=1 - ni, look=(-0.8, 0))
    # Paçoca: dorme no tapete até rir da Vó
    laugh = clamp((t - L[4][2] + 0.2) / 0.3)
    draw_pacoca(ctx, 380, FLOOR + 110, t, 0.62, laugh=laugh, wag=0.3 + laugh)
    if laugh <= 0:
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            text_c(ctx, "z", 480 + ph * 60, FLOOR - 40 - ph * 120, int(30 + 20 * ph), hexc('6e7891'))
    if t > L[4][2] - 0.1:
        pop_badge(ctx, 860, 560, "VISUALIZOU!", (t - L[4][2] + 0.1) * 1.4, hexc('7fd3ff'), 56)
    subtitle(ctx, "piada", t)

def s_end(ctx, t, T):
    draw_room(ctx, t)
    draw_pombo(ctx, 965, 566, t, 1.15, typing=True, bub_dx=-170)
    draw_doll(ctx, BETO, 560, FLOOR, t, s=1.42, mood="laugh", armL="dance", armR="dance", jump=25 * abs(math.sin(t * 7)))
    draw_doll(ctx, NENA, 890, FLOOR, t, s=1.32, mood="laugh", armL="hip", armR="heart", jump=15 * abs(math.sin(t * 6)))
    draw_doll(ctx, TICO, 190, FLOOR, t, s=1.22, mood="laugh", talk=speaking("end", t, "tico"), armL="wave", armR="wave",
              jump=30 * abs(math.sin(t * 8)))
    draw_pacoca(ctx, 380, FLOOR + 110, t, 0.62, laugh=1)
    q = back_out(clamp(t / 0.5))
    ctx.save(); ctx.translate(W / 2, 470); ctx.scale(q, q)
    font(ctx, 46); w_ = ctx.text_extents("@focusanimation1124").x_advance + 60
    rrect(ctx, -w_ / 2, -50, w_, 76, 38); fill_stroke(ctx, hexc('ff5d8f'), 6)
    text_c(ctx, "@focusanimation1124", 0, 4, 46, (1, 1, 1)); ctx.restore()
    rnd = random.Random(7)
    for i in range(50):
        x0 = rnd.uniform(0, W); y = -40 + t * rnd.uniform(300, 600) - rnd.uniform(0, 300)
        if -40 < y < H:
            ctx.save(); ctx.translate(x0, y); ctx.rotate(t * 4 + i)
            ctx.set_source_rgb(*[hexc('ff5d8f'), hexc('ffd84d'), hexc('39d0ff'), hexc('7be07b')][i % 4]); ctx.rectangle(-9, -5, 18, 10); ctx.fill(); ctx.restore()
    subtitle(ctx, "end", t)

SCENE_FUNCS = {"piada": s_piada, "end": s_end}

def sfx_events(Ln, starts, T):
    pt = Ln("piada", 3)[0] + Ln("piada", 3)[1] * 0.55
    return [dict(sfx="pop", t=0.05, gain=0.5), dict(sfx="sparkle", t=Ln("piada", 1)[0] + 0.3, gain=0.5),
            dict(sfx="pop", t=pt, gain=0.6), dict(sfx="trip", t=Ln("piada", 4)[2] - 0.1, gain=0.6),
            dict(sfx="trip", t=Ln("piada", 5)[0], gain=0.5), dict(sfx="sparkle", t=starts["end"] + 0.1, gain=0.5)]
MUSIC_FIT = False
