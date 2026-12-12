"""SUPER PRODUÇÃO 3D — "O Julgamento da Uva-Passa" (polêmica de costume com comédia: uva-passa no arroz?).
Elenco 3D (assets/cast3d): Juiz Ovinho, Seu Arroz (acusação), Dona Uva-Passa (ré), Brócolis (testemunha).
Câmera que dá zoom em quem fala, martelo com tremor de tela, holofote, final com votação CULPADA x INOCENTE."""
import math, random, os
if "draw_doll" in globals():
    _b3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodes", "batata3d.py")
    exec(compile(open(_b3, encoding="utf-8").read(), _b3, "exec"), globals())   # toon/blit/subtitle/pop_badge/confetti

TITLE = "O julgamento da Uva-Passa"
TOP_BANNER = "UVA-PASSA NO ARROZ: CULPADA?"
ORDER = ["tribunal", "end"]
PAD = 0.5
MUSIC_FIT = False
SCRIPT = {
    "tribunal": [("juiz", "SILÊNCIO no tribunal! Hoje é o julgamento da Uva-Passa!", 0.15),
                 ("arroz", "Excelência, ela invadiu o meu prato sem ser convidada!", 0.15),
                 ("uva", "Invadi não, meu bem! Eu dou um toque de CLASSE!", 0.15),
                 ("brocolis", "Eu vi tudo! Ela se disfarçou de feijão pra entrar!", 0.2),
                 ("uva", "CALÚNIA! Eu só sou uma uva que tomou sol demais!", 0.1),
                 ("juiz", "Esse tribunal não consegue decidir... quem decide é VOCÊ!", 0.35)],
    "end":      [("juiz", "Uva-passa no arroz: culpada ou inocente? Comenta e segue o canal!", 0.3)],
}
NAMES = {"juiz": "JUIZ OVINHO", "arroz": "SEU ARROZ", "uva": "DONA UVA-PASSA", "brocolis": "BRÓCOLIS (TESTEMUNHA)"}
if "hexc" in globals():
    NAME_COL = {"juiz": hexc('3a3a3a'), "arroz": hexc('2f6fd6'), "uva": hexc('7a2e8a'), "brocolis": hexc('2f8f5b')}
HEIGHT = {"juiz": 360, "arroz": 470, "uva": 500, "brocolis": 400}
COUNTER = 1560
SUB_TOP = 1655
POS = {"juiz": (540, 930), "arroz": (230, COUNTER), "uva": (850, COUNTER), "brocolis": (545, COUNTER)}

def draw_bg(ctx, t):
    s = img("tribunal.jpg")
    ctx.set_source_surface(s, 0, 0); ctx.paint()

def camera(ctx, scene, t, extra=0.0):
    """zoom suave na direção de quem está falando"""
    tx, ty, z = W / 2, H / 2, 1.0
    for l in TIM[scene]["lines"]:
        a = clamp((t - l["start"] + 0.15) / 0.35) * clamp((l["start"] + l["dur"] + 0.4 - t) / 0.35)
        if a > 0:
            px, py = POS.get(l["who"], (W / 2, H / 2)); py = py - HEIGHT.get(l["who"], 400) * 0.6
            tx, ty, z = lerp(tx, px, a * 0.45), lerp(ty, py, a * 0.35), lerp(z, 1.10, a)
    z += extra
    ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-tx, -ty)

def gavel_bang(ctx, t, t0):
    """PÁ! com tremor"""
    p = t - t0
    if 0 <= p < 0.7:
        q = back_out(clamp(p / 0.15))
        ctx.save(); ctx.translate(700, 700); ctx.scale(q, q); ctx.rotate(-0.12)
        text_c(ctx, "PÁ!", 0, 0, 130, hexc('ffd84d'), outline=INK, ow=14); ctx.restore()
        for k in range(10):
            a = k / 10 * 2 * math.pi
            ctx.set_source_rgba(1, 0.9, 0.3, 1 - p / 0.7); ctx.set_line_width(8)
            ctx.move_to(640 + math.cos(a) * 60, 860 + math.sin(a) * 30)
            ctx.line_to(640 + math.cos(a) * (90 + 200 * p), 860 + math.sin(a) * (45 + 100 * p)); ctx.stroke()

def shake(t, t0, amp=18):
    p = t - t0
    return (amp * math.sin(p * 90) * max(0, 1 - p / 0.4), amp * 0.6 * math.cos(p * 77) * max(0, 1 - p / 0.4)) if 0 <= p < 0.4 else (0, 0)

def spotlight(ctx, x, y, a):
    if a <= 0: return
    ctx.save(); ctx.set_source_rgba(0, 0, 0, 0.45 * a); ctx.rectangle(0, 0, W, H)
    ctx.new_sub_path(); ctx.arc_negative(x, y, 330, 2 * math.pi, 0); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.fill(); ctx.restore()
    g = cairo.RadialGradient(x, y, 40, x, y, 360); g.add_color_stop_rgba(0, 1, 1, 0.85, 0.25 * a); g.add_color_stop_rgba(1, 1, 1, 0.85, 0)
    ctx.set_source(g); ctx.paint()

def s_tribunal(ctx, t, T):
    L = [Ln("tribunal", i) for i in range(6)]
    bangs = [L[0][0] + 0.1, L[0][0] + 0.55, L[5][0] + 0.2]
    sx = sy = 0
    for b in bangs:
        dx, dy = shake(t, b); sx += dx; sy += dy
    ctx.save(); ctx.translate(sx, sy)
    camera(ctx, "tribunal", t)
    draw_bg(ctx, t)
    # Juiz Ovinho atrás do bancada (martelando)
    jx, jy = POS["juiz"]
    hit = any(0 <= t - b < 0.25 for b in bangs)
    toon(ctx, "juiz", jx, t, "tribunal", y=jy, jump=30 if hit else 0, squash=-0.08 if hit else 0,
         rot=-0.15 * math.sin(t * 3) if L[5][0] < t < L[5][2] else 0, sweat=L[5][0] < t < L[5][2])
    # Seu Arroz (acusação) à esquerda
    ang = L[1][0] < t < L[1][2] + 0.3
    toon(ctx, "arroz", 230, t, "tribunal", jump=hopj(t, 7, 30) if ang else 0, shake=0.6 if ang else 0,
         rot=0.1 if ang else 0, sweat=L[4][0] < t)
    # Dona Uva-Passa (ré) à direita — entra desfilando
    ui = ease_out(clamp((t - 0.3) / 0.8))
    diva = L[2][0] < t < L[2][2] or L[4][0] < t < L[4][2]
    toon(ctx, "uva", lerp(W + 260, 850, ui), t, "tribunal", jump=hopj(t, 3, 15) if diva else 0,
         rot=-0.12 * math.sin(t * 5) if diva else 0.04 * math.sin(t * 2), shine=1 if L[2][0] < t < L[2][2] else 0,
         shake=1 if L[4][0] < t < L[4][0] + 0.6 else 0)
    # Brócolis (testemunha) pula do chão no meio
    bi = ease_out(clamp((t - L[3][0] + 0.5) / 0.45)) if t > L[3][0] - 0.5 else 0
    if bi > 0:
        toon(ctx, "brocolis", 545, t, "tribunal", y=COUNTER + (1 - bi) * 500, jump=hopj(t, 9, 50) if t < L[3][2] else 0,
             rot=0.15 * math.sin(t * 10) if t < L[3][2] else 0, scale=0.9)
    # holofote dramático no "CALÚNIA!"
    if L[4][0] - 0.1 < t < L[4][2] + 0.2:
        spotlight(ctx, 850, COUNTER - 270, clamp((t - L[4][0] + 0.1) / 0.2))
    ctx.restore()
    for b in bangs: gavel_bang(ctx, t, b)
    if L[2][0] + 1.6 < t: pop_badge(ctx, 820, 640, "TOQUE DE CLASSE?", (t - L[2][0] - 1.6) * 1.5, hexc('e9c3ff')) if t < L[3][0] else None
    if L[3][0] + 1.4 < t < L[4][0]: pop_badge(ctx, 540, 640, "DISFARCE DE FEIJÃO!", (t - L[3][0] - 1.4) * 1.5, hexc('ffd84d'))
    if L[4][0] + 1.2 < t < L[5][0]: pop_badge(ctx, 540, 640, "UVA QUE TOMOU SOL!", (t - L[4][0] - 1.2) * 1.5, hexc('ffb36b'))
    if t > L[5][0] + 1.5:
        q = back_out(clamp((t - L[5][0] - 1.5) / 0.3))
        ctx.save(); ctx.translate(W / 2, 620); ctx.scale(q, q); ctx.rotate(-0.04)
        text_c(ctx, "VOCÊ DECIDE!", 0, 0, 110, RED, outline=(1, 1, 1), ow=22); ctx.restore()
    subtitle(ctx, "tribunal", t)

def vote_btn(ctx, t, t0, x, y, label, col, pulse):
    if t < t0: return
    q = back_out(clamp((t - t0) / 0.3)) * (1 + 0.05 * math.sin(t * 8 + pulse))
    ctx.save(); ctx.translate(x, y); ctx.scale(q, q)
    rrect(ctx, -220, -70, 440, 140, 50); fill_stroke(ctx, col, 8)
    text_c(ctx, label, 0, 26, 76, (1, 1, 1), outline=INK, ow=8); ctx.restore()

def s_end(ctx, t, T):
    draw_bg(ctx, t)
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.paint()
    toon(ctx, "uva", 540, t, "end", y=1330, scale=1.25, shine=1, rot=0.06 * math.sin(t * 3))
    toon(ctx, "arroz", 170, t, "end", y=1560, scale=0.75, rot=0.1, jump=hopj(t, 5, 15))
    toon(ctx, "juiz", 900, t, "end", y=1560, scale=1.0, jump=hopj(t, 6, 20))
    vote_btn(ctx, t, 0.2, 290, 420, "CULPADA", hexc('e0322b'), 0)
    vote_btn(ctx, t, 0.45, 790, 420, "INOCENTE", hexc('2f8f5b'), 1.5)
    q = back_out(clamp((t - 0.7) / 0.4))
    ctx.save(); ctx.translate(W / 2, 600); ctx.scale(q, q)
    text_c(ctx, "VOTA NOS COMENTÁRIOS!", 0, 0, 66, hexc('ffd84d'), outline=INK, ow=12); ctx.restore()
    font(ctx, 40); w_ = ctx.text_extents("@focusanimation1124").x_advance + 50
    rrect(ctx, W / 2 - w_ / 2, 690, w_, 64, 32); fill_stroke(ctx, hexc('ff5d8f'), 5)
    text_c(ctx, "@focusanimation1124", W / 2, 735, 40, (1, 1, 1))
    confetti(ctx, t, 0.3)
    subtitle(ctx, "end", t)

SCENE_FUNCS = {"tribunal": s_tribunal, "end": s_end}

def sfx_events(Ln, starts, T):
    L0 = Ln("tribunal", 0); L5 = Ln("tribunal", 5)
    return [dict(sfx="trip", t=L0[0] + 0.1, gain=0.7), dict(sfx="trip", t=L0[0] + 0.55, gain=0.7),
            dict(sfx="sparkle", t=Ln("tribunal", 2)[0] + 0.2, gain=0.6), dict(sfx="pop", t=Ln("tribunal", 3)[0] - 0.4, gain=0.6),
            dict(sfx="trip", t=Ln("tribunal", 4)[0], gain=0.5), dict(sfx="trip", t=L5[0] + 0.2, gain=0.7),
            dict(sfx="sparkle", t=starts["end"] + 0.2, gain=0.6), dict(sfx="pop", t=starts["end"] + 0.45, gain=0.5)]
