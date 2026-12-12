"""REMAKE 01 (do hit "Cadê o bolo que deixei na geladeira?", 15 mil views) — versão ORIGINAL e profissional
com a Família Gargalhada. Formato dos hits do canal: foto real de fundo, pergunta-gancho num quadro branco no topo,
bonecos grandes, legenda karaokê (palavra por palavra, destaque vermelho) e ~20 s."""
import math, random, os
if "draw_doll" in globals():
    _p1 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodes", "piada01_pombo.py")
    exec(compile(open(_p1, encoding="utf-8").read(), _p1, "exec"), globals())

TITLE = "Cadê o bolo?"
TOP_BANNER = None
ORDER = ["bolo", "end"]
PAD = 0.4
MUSIC_FIT = False
BG_PHOTO = os.environ.get("BG_PHOTO", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "bg_cozinha_real.png"))
SCRIPT = {
    "bolo": [("nena", "Tico... cadê o bolo que eu deixei na geladeira?", 0.1),
             ("tico", "Que bolo, vó?", 0.1),
             ("nena", "Esse que tá saindo pela sua orelha!", 0.1),
             ("tico", "Eu só guardei ele num lugar mais seguro... dentro de mim!", 0.15),
             ("beto", "Eu também guardei um pedacinho, Nena!", 0.25)],
    "end":  [("nena", "Nessa casa ninguém come... mas o bolo some! Comenta aí: quem é o ladrão de bolo da sua casa?", 0.15)],
}
FLOOR = 1560
_BG = {}
def photo_bg(ctx, t):
    if "s" not in _BG:
        _BG["s"] = cairo.ImageSurface.create_from_png(BG_PHOTO)
    s = _BG["s"]; k = max(W / s.get_width(), H / s.get_height()) * (1.03 + 0.012 * math.sin(t * 0.4))
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(k, k); ctx.translate(-s.get_width() / 2, -s.get_height() / 2)
    ctx.set_source_surface(s, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD); ctx.paint(); ctx.restore()

def hook_box(ctx, t, text, y=330, size=84):
    """quadro branco com a pergunta (igual aos hits do canal)"""
    q = back_out(clamp(t / 0.35))
    font(ctx, size); lines = text.split("\n"); lh = size * 1.18
    bw = max(ctx.text_extents(l).x_advance for l in lines) + 70; bh = lh * len(lines) + 40
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(q, q)
    ctx.set_source_rgba(0, 0, 0, 0.25); rrect(ctx, -bw / 2 + 8, -bh / 2 + 10, bw, bh, 10); ctx.fill()
    rrect(ctx, -bw / 2, -bh / 2, bw, bh, 10); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    for i, l in enumerate(lines):
        text_c(ctx, l, 0, -bh / 2 + 20 + lh * 0.82 + i * lh, size, (0.05, 0.05, 0.05))
    ctx.restore()

def karaoke(ctx, scene, t):
    """legenda palavra por palavra: mostra 3–4 palavras, destaca a falada com caixa vermelha"""
    for l in TIM[scene]["lines"]:
        s0, d = l["start"], l["dur"]
        if not (s0 - 0.02 <= t <= s0 + d + 0.15): continue
        words = l["text"].replace("...", "… ").split()
        lens = [len(w) + 2 for w in words]; tot = sum(lens)
        t_rel = clamp((t - s0 - 0.05) / max(0.3, d - 0.25)); acc, cur = 0, len(words) - 1
        for i, ln in enumerate(lens):
            acc += ln / tot
            if t_rel <= acc: cur = i; break
        g0 = (cur // 3) * 3; grp = words[g0:g0 + 3]
        size = 74; font(ctx, size)
        sp = ctx.text_extents(" ").x_advance
        ws = [ctx.text_extents(w.upper()).x_advance for w in grp]
        total = sum(ws) + sp * (len(grp) - 1); x = W / 2 - total / 2; y = 1500
        for i, w in enumerate(grp):
            if g0 + i == cur:
                rrect(ctx, x - 12, y - size * 0.82, ws[i] + 24, size * 1.08, 12); ctx.set_source_rgb(*hexc('e0322b')); ctx.fill()
            text_c(ctx, w.upper(), x + ws[i] / 2, y, size, (1, 1, 1) if g0 + i == cur else hexc('ffe14d'), outline=(0, 0, 0), ow=10)
            x += ws[i] + sp

def cake(ctx, x, y, s, missing=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 10, 170, 34); fill_stroke(ctx, (1, 1, 1), 6)
    ctx.new_path(); ctx.move_to(-130, 0); ctx.line_to(-130, -110); ctx.curve_to(-130, -150, 130, -150, 130, -110); ctx.line_to(130, 0)
    ctx.curve_to(130, 30, -130, 30, -130, 0); ctx.close_path(); fill_stroke(ctx, hexc('6b3a1f'), 6)
    ctx.new_path(); ctx.move_to(-130, -110); ctx.curve_to(-130, -150, 130, -150, 130, -110); ctx.curve_to(130, -80, -130, -80, -130, -110)
    ctx.close_path(); fill_stroke(ctx, hexc('3d1f0f'), 5)
    for k in range(7):
        ctx.arc(-110 + k * 36, -98 + (k % 2) * 6, 10, 0, math.pi); ctx.set_source_rgb(*hexc('3d1f0f')); ctx.fill()
    if missing > 0:   # fatia que sumiu
        ctx.new_path(); ctx.move_to(10, -100); ctx.line_to(130 * missing + 10, -120); ctx.line_to(130 * missing + 10, 10); ctx.line_to(10, 20); ctx.close_path()
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()

def crumbs(ctx, x, y, t, n=10, seed=1, spread=60):
    rnd = random.Random(seed)
    for i in range(n):
        ph = (t * 1.4 + rnd.random()) % 1
        ctx.arc(x + rnd.uniform(-spread, spread) + ph * rnd.uniform(-40, 40), y + ph * 160, 7 * (1 - ph * 0.5), 0, 2 * math.pi)
        ctx.set_source_rgba(*hexc('6b3a1f'), 1 - ph); ctx.fill()

def s_bolo(ctx, t, T):
    photo_bg(ctx, t)
    L = [Ln("bolo", i) for i in range(5)]
    sp = lambda w: speaking("bolo", t, w)
    hook_box(ctx, t, "Cadê o BOLO?")
    # bolo na mesa com uma fatia gigante faltando
    # Vó Nena
    nmood = "sly" if t < L[1][0] else ("angry" if t < L[3][2] else "shock")
    draw_doll(ctx, NENA, 290, FLOOR, t, s=1.45, mood=nmood, talk=sp("nena"), armL="hip",
              armR="talk" if sp("nena") else ("face" if t > L[4][0] else "hip"), look=(0.7, 0),
              explode=clamp((t - L[4][0] - 0.6) / 0.3) if t > L[4][0] + 0.6 else 0)
    # Tico com a boca cheia e farelo caindo
    full = 1.0 if t < L[3][0] else 0.4
    draw_doll(ctx, TICO, 700, FLOOR, t, s=1.3, mood="happy" if t < L[2][0] else ("shock" if t < L[3][0] else "laugh"),
              talk=sp("tico"), cheeks_full=full if not sp("tico") else 0, armL="rest" if t < L[3][0] else "heart",
              armR="talk", look=(-0.7, 0), jump=20 * abs(math.sin(t * 8)) if L[3][0] < t < L[3][2] else 0)
    crumbs(ctx, 700, FLOOR - 560, t, 8, 3, 40)
    if L[2][0] + 0.8 < t < L[3][0] + 0.5:   # bolo saindo pela orelha
        for k in range(6):
            ph = (t * 2 + k / 6) % 1
            ctx.arc(700 + 160 + ph * 80, FLOOR - 640 - ph * 60 + math.sin(ph * 9) * 10, 12, 0, 2 * math.pi)
            ctx.set_source_rgb(*hexc('6b3a1f')); ctx.fill()
    # Vô Beto entra de fininho com bigode de chocolate
    bi = ease_out(clamp((t - L[4][0] + 0.6) / 0.6)) if t > L[4][0] - 0.6 else 0
    if bi > 0:
        bx = lerp(W + 260, 930, bi)
        draw_doll(ctx, BETO, bx, FLOOR, t, s=1.35, mood="sly", talk=sp("beto"), cheeks_full=0.8 if not sp("beto") else 0,
                  armL="wave", armR="rest", walk=1 - bi, look=(-0.8, 0))
        ctx.save(); ctx.translate(bx, FLOOR - 1.35 * 382); ctx.scale(1.35, 1.35)   # bigode sujo de chocolate
        ellipse(ctx, 0, 0, 70, 12); ctx.set_source_rgba(*hexc('4a2512'), 0.85); ctx.fill(); ctx.restore()
        crumbs(ctx, bx, FLOOR - 520, t, 6, 9, 30)
    cake(ctx, 820, 1730, 0.85, missing=0.9)
    karaoke(ctx, "bolo", t)

def s_end(ctx, t, T):
    photo_bg(ctx, t)
    hook_box(ctx, t, "Quem é o ladrão\nde bolo da sua casa?", y=360, size=70)
    draw_doll(ctx, NENA, 300, FLOOR, t, s=1.4, mood="angry", talk=speaking("end", t, "nena"), armL="hip", armR="front")
    draw_doll(ctx, TICO, 640, FLOOR, t, s=1.15, mood="laugh", cheeks_full=0.6, armL="dance", armR="dance", jump=20 * abs(math.sin(t * 7)))
    draw_doll(ctx, BETO, 900, FLOOR, t, s=1.3, mood="laugh", cheeks_full=0.6, armL="dance", armR="wave", jump=15 * abs(math.sin(t * 6 + 1)))
    cake(ctx, 540, 1640, 0.8, missing=1.0)
    if t > T - 3.2:
        q = back_out(clamp((t - T + 3.2) / 0.3))
        ctx.save(); ctx.translate(W / 2, 700); ctx.scale(q, q)
        text_c(ctx, "COMENTA AÍ!", 0, 0, 96, hexc('ffe14d'), outline=(0, 0, 0), ow=14); ctx.restore()
    font(ctx, 38); w_ = ctx.text_extents("@focusanimation1124").x_advance + 50
    rrect(ctx, W / 2 - w_ / 2, 1700, w_, 62, 31); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill()
    text_c(ctx, "@focusanimation1124", W / 2, 1743, 38, (1, 1, 1))
    karaoke(ctx, "end", t)

SCENE_FUNCS = {"bolo": s_bolo, "end": s_end}

def sfx_events(Ln, starts, T):
    return [dict(sfx="pop", t=0.05, gain=0.5), dict(sfx="trip", t=Ln("bolo", 2)[0], gain=0.5),
            dict(sfx="sparkle", t=Ln("bolo", 3)[0] + 0.5, gain=0.5), dict(sfx="pop", t=Ln("bolo", 4)[0] - 0.5, gain=0.5),
            dict(sfx="trip", t=Ln("bolo", 4)[2] + 0.3, gain=0.6), dict(sfx="pop", t=starts["end"] + 0.1, gain=0.5)]
