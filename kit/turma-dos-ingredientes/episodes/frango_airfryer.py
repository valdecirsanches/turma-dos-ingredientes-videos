"""EPISÓDIO TESTE: Frango com legumes na airfryer (receita LEVE, sem fritura).
Turma animada: Ovinho, Dona Canela (narra), convidados Dona Cenoura (vaidosa, rival da Canela) e Brócolis (se acha árvore).
Vozes: Ovinho Jonas IGmfzACCDHYu8YfQJuVi | Canela/narr Bianca HReOQZPV9tH5iTEnSbGo |
       Cenoura Lucinda fs3nd19KF2GO2hLTzkBm | Brócolis Zel O4zHchxaTYyyLhoM3tNt"""

if "draw_bg" in globals():   # reaproveita os utensílios do episódio de referência (só com o motor carregado)
    _rb = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodes", "rabanada.py")
    exec(compile(open(_rb, encoding="utf-8").read(), _rb, "exec"), globals())

TITLE = "Frango com legumes na airfryer"
TOP_BANNER = "FRANGO FIT NA AIRFRYER EM 20 MINUTOS!"
ORDER = ["intro", "ingr", "season", "cut", "mix", "air", "end"]
PAD = 0.6
SCRIPT = {
    "intro": [("ovinho", "Hoje é comida LEVE na AIRFRYER!", 0.8),
              ("canela", "Leve? Querido, leve, linda e cheirosa sou EU.", 0.5),
              ("cenoura", "Com licença! Chegou a estrela LARANJA!", 0.4),
              ("canela", "Estrela? Aqui só tem UMA, meu bem!", 0.2),
              ("ovinho", "Ai não... briga de diva de NOVO!", 0.3)],
    "ingr":  [("narr", "Você vai precisar de: quinhentos gramas de peito de frango em cubos, uma cenoura, uma abobrinha, um brócolis pequeno, dois dentes de alho, meio limão, uma colher de azeite, sal, páprica e orégano.", 0.6),
              ("brocolis", "Eu sou uma ÁRVORE! Pequena... mas uma árvore!", 0.4),
              ("ovinho", "E eu? Não tô na lista?", 0.3),
              ("canela", "Hoje você só apresenta, ovo. Respira.", 0.3)],
    "season": [("narr", "Tempere o frango com o alho amassado, o suco de meio limão, sal, páprica e orégano. Deixe pegar gosto por dez minutos.", 0.5),
               ("ovinho", "AI! Limão no olho! LIMÃO NO OLHO!", 0.3),
               ("canela", "Isso é que é tempero DRAMÁTICO.", 0.3)],
    "cut":   [("narr", "Corte a cenoura em rodelas finas, a abobrinha em meia-lua, e separe o brócolis em buquinhos.", 0.5),
              ("cenoura", "Rodelas?! Meu ROSTO não!", 0.3),
              ("brocolis", "Buquinhos? Virei arranjo de NOIVA!", 0.3),
              ("canela", "Joga o buquê, Brócolis! Quem pegar, casa!", 0.3),
              ("ovinho", "PEGUEI! Vou casar!", 0.3)],
    "mix":   [("narr", "Junte tudo numa tigela com uma colher de azeite e misture bem.", 0.5),
              ("ovinho", "Só UMA colher de azeite?", 0.3),
              ("canela", "É comida leve, meu bem. Sem fritura, só FOFURA.", 0.3)],
    "air":   [("narr", "Coloque na airfryer preaquecida a duzentos graus, por vinte minutos. Na metade do tempo, abra e chacoalhe o cesto.", 0.5),
              ("brocolis", "Aaah... sauna seca! Que delícia!", 0.4),
              ("cenoura", "Tô ficando BRONZEADA!", 0.3),
              ("ovinho", "TERREMOTO! Segura que vai chacoalhar!", 0.3)],
    "end":   [("cenoura", "Bronzeada e LEVE. Eu sou a estrela!", 1.0),
              ("canela", "Empate, querida. Duas estrelas!", 0.3),
              ("ovinho", "Segue o canal! Daqui a dois dias tem mais receita!", 0.3)],
}
ORANGE = hexc('f28a1e') if "hexc" in globals() else (0.95, 0.54, 0.12)
GUEST_COL = {"pao": (1, 0.94, 0.83), "leite": (0.89, 0.94, 1), "cenoura": (1, 0.9, 0.78), "brocolis": (0.86, 0.97, 0.85)}
GUEST_BUB = {"intro": ((545, 1010), (545, 1150)), "ingr": ((545, 1240), (545, 1300)),
             "cut": {"cenoura": ((560, 1000), (600, 1150)), "brocolis": ((560, 1000), (520, 1150))},
             "air": ((545, 1040), (545, 1180)), "end": ((545, 1030), (545, 1170))}

# ---------------------------------------------------------------- personagens convidados
def draw_cenoura(ctx, x, yf, t, s=1.0, mood='diva', talk=False, jump=0.0, tan=0.0, shades=0.0, shake=0.0, rot=0.0):
    """Dona Cenoura: cenoura vaidosa (cílios, batom, cabeleira de folhas)"""
    tk = talk_amt(t, talk)
    ctx.save(); ctx.translate(x + (math.sin(t * 60) * 6 * shake), yf - jump); ctx.rotate(rot); ctx.scale(s, s)
    ellipse(ctx, 0, 6, 70, 12); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    sway = math.sin(t * 2.4) * 0.04
    ctx.rotate(sway)
    # perninhas
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        ctx.move_to(sd * 16, -40); ctx.line_to(sd * 22, 0); ctx.stroke()
        ellipse(ctx, sd * 30, 2, 18, 8); fill_stroke(ctx, hexc('e0457b'), 4)
    # corpo (cone de ponta para baixo)
    col = mix(hexc('f28a1e'), hexc('b8541a'), tan * 0.6)
    ctx.move_to(-95, -380); ctx.curve_to(-100, -260, -40, -80, 0, -30); ctx.curve_to(40, -80, 100, -260, 95, -380)
    ctx.curve_to(60, -410, -60, -410, -95, -380); ctx.close_path(); fill_stroke(ctx, col, 7)
    ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(4)
    for yy, w in ((-300, 50), (-220, 40), (-150, 26)):
        ctx.move_to(-w, yy); ctx.line_to(-w + 22, yy + 4); ctx.stroke(); ctx.move_to(w - 18, yy + 20); ctx.line_to(w, yy + 16); ctx.stroke()
    # folhas (cabeleira)
    for k, a in enumerate((-0.7, -0.35, 0, 0.35, 0.7)):
        ctx.save(); ctx.translate(0, -395); ctx.rotate(a + math.sin(t * 4 + k) * 0.08)
        ctx.move_to(0, 0); ctx.curve_to(-26, -60, -10, -120, 0, -140); ctx.curve_to(10, -120, 26, -60, 0, 0)
        fill_stroke(ctx, hexc('3faa4f'), 5); ctx.restore()
    # bracinhos
    ctx.set_source_rgb(*INK); ctx.set_line_width(8)
    arm = math.sin(t * 5) * 0.3 if mood == 'diva' else 0.6
    for sd in (-1, 1):
        ctx.move_to(sd * 85, -260); ctx.line_to(sd * (135 + 15 * arm), -300 - 50 * arm * sd); ctx.stroke()
    # rosto
    fy = -300
    bl = blink_at(t, 1.3)
    if mood == 'happy_closed':
        for sd in (-1, 1):
            ctx.new_path(); ctx.arc(sd * 30, fy, 14, 1.15 * math.pi, 1.85 * math.pi); ctx.set_line_width(6); ctx.set_source_rgb(*INK); ctx.stroke()
    else:
        big = mood in ('shock', 'scared')
        for sd in (-1, 1):
            eye(ctx, sd * 30, fy, 1.2 if big else 1.0, bl, big=big)
            ctx.set_source_rgb(*INK); ctx.set_line_width(4)
            for k in range(3):   # cílios
                ctx.move_to(sd * (24 + k * 7), fy - 18); ctx.line_to(sd * (28 + k * 9), fy - 32); ctx.stroke()
    if shades > 0:
        ctx.save(); ctx.translate(0, fy - 40 * (1 - shades))
        for sd in (-1, 1):
            rrect(ctx, sd * 30 - 26, -16, 52, 32, 12); ctx.set_source_rgba(0.1, 0.1, 0.15, shades); ctx.fill()
        ctx.set_source_rgba(0.1, 0.1, 0.15, shades); ctx.set_line_width(5); ctx.move_to(-6, -4); ctx.line_to(6, -4); ctx.stroke()
        ctx.restore()
    for sd in (-1, 1):
        ellipse(ctx, sd * 52, fy + 28, 14, 9); ctx.set_source_rgba(*hexc('ff6f8a'), 0.6); ctx.fill()
    m = 'shock' if mood in ('shock', 'scared') else ('smug' if mood == 'smug' else 'happy')
    mouth(ctx, 0, fy + 44, 0.9, m, tk)
    ctx.set_source_rgba(*hexc('e0245e'), 0.55); ellipse(ctx, 0, fy + 46, 20 + 6 * tk, 6 + 10 * tk); ctx.fill()   # batom
    ctx.restore()

def draw_brocolis(ctx, x, yf, t, s=1.0, mood='happy', talk=False, jump=0.0, shake=0.0, florets=1.0, rot=0.0):
    """Brócolis: se acha uma árvore. florets<1 = perdeu buquinhos"""
    tk = talk_amt(t, talk)
    ctx.save(); ctx.translate(x + math.sin(t * 60) * 6 * shake, yf - jump); ctx.rotate(rot); ctx.scale(s, s)
    ellipse(ctx, 0, 6, 70, 12); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        ctx.move_to(sd * 18, -40); ctx.line_to(sd * 24, 0); ctx.stroke()
        ellipse(ctx, sd * 32, 2, 18, 8); fill_stroke(ctx, hexc('6b4a2b'), 4)
    # talo
    ctx.move_to(-45, -40); ctx.line_to(-38, -190); ctx.line_to(38, -190); ctx.line_to(45, -40); ctx.curve_to(20, -30, -20, -30, -45, -40)
    ctx.close_path(); fill_stroke(ctx, hexc('a8d68a'), 7)
    # copa de buquinhos
    rnd = random.Random(3)
    pts = [(-90, -230), (-45, -275), (0, -300), (45, -275), (90, -230), (-60, -205), (60, -205), (0, -240), (-25, -320), (25, -320)]
    n = max(3, int(len(pts) * florets))
    for i, (px, py) in enumerate(pts[:n]):
        wob = math.sin(t * 3 + i) * 3
        ctx.arc(px + wob, py, 52, 0, 2 * math.pi); fill_stroke(ctx, mix(hexc('2f8f3f'), hexc('49b356'), rnd.random()), 6)
    for i in range(18):
        ctx.arc(rnd.uniform(-110, 110), rnd.uniform(-340, -190), 6, 0, 2 * math.pi); ctx.set_source_rgba(*hexc('1f6a2d'), 0.6); ctx.fill()
    # bracinhos
    ctx.set_source_rgb(*INK); ctx.set_line_width(8)
    up = 1 if mood in ('proud', 'shock') else 0
    for sd in (-1, 1):
        ctx.move_to(sd * 40, -130); ctx.line_to(sd * (95 + 10 * math.sin(t * 6)), -150 - 80 * up); ctx.stroke()
    # rosto no talo
    fy = -140; bl = blink_at(t, 0.7)
    if mood == 'relax':
        for sd in (-1, 1):
            ctx.new_path(); ctx.arc(sd * 18, fy, 10, 0.15 * math.pi, 0.85 * math.pi); ctx.set_line_width(5); ctx.set_source_rgb(*INK); ctx.stroke()
    else:
        for sd in (-1, 1): eye(ctx, sd * 18, fy, 0.8, bl, big=mood == 'shock')
    mouth(ctx, 0, fy + 38, 0.7, 'shock' if mood == 'shock' else 'happy', tk)
    ctx.restore()

# ---------------------------------------------------------------- utensílios deste episódio
def chicken(ctx, x, y, s=1.0, cooked=0.0, seed=0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot + (seed % 5) * 0.2); ctx.scale(s, s)
    rrect(ctx, -30, -26, 60, 52, 14); fill_stroke(ctx, mix(hexc('f6d9c4'), hexc('d98f3c'), cooked), 5)
    ctx.set_source_rgba(*hexc('c4471f'), 0.5 + 0.3 * cooked)   # páprica
    rnd = random.Random(seed)
    for _ in range(5): ctx.arc(rnd.uniform(-20, 20), rnd.uniform(-16, 16), 3, 0, 2 * math.pi); ctx.fill()
    ctx.restore()

def carrot_slice(ctx, x, y, s=1.0, cooked=0.0, face=False, t=0.0, mood='happy', talk=False, seed=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    c = mix(hexc('f28a1e'), hexc('c4621a'), cooked)
    ctx.arc(0, 0, 34, 0, 2 * math.pi); fill_stroke(ctx, c, 5)
    ctx.arc(0, 0, 18, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.85, 0.5, 0.6); ctx.fill()
    if face:
        bl = blink_at(t, seed)
        eye(ctx, -11, -4, 0.45, bl); eye(ctx, 11, -4, 0.45, bl); mouth(ctx, 0, 14, 0.35, mood, talk)
    ctx.restore()

def zucchini(ctx, x, y, s=1.0, cooked=0.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, 0, 34, math.pi, 2 * math.pi); ctx.close_path(); fill_stroke(ctx, mix(hexc('f1f5d0'), hexc('d8c27a'), cooked), 5)
    ctx.new_path(); ctx.arc(0, 0, 34, math.pi, 2 * math.pi); ctx.set_line_width(8); ctx.set_source_rgb(*hexc('3b7d2e')); ctx.stroke()
    ctx.restore()

def floret(ctx, x, y, s=1.0, cooked=0.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -9, -10, 18, 40, 8); fill_stroke(ctx, hexc('a8d68a'), 4)
    for px, py in ((-16, -18), (0, -28), (16, -18)):
        ctx.arc(px, py, 18, 0, 2 * math.pi); fill_stroke(ctx, mix(hexc('2f8f3f'), hexc('3c6a1f'), cooked), 4)
    ctx.restore()

def garlic(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -34); ctx.curve_to(30, -10, 26, 26, 0, 28); ctx.curve_to(-26, 26, -30, -10, 0, -34); fill_stroke(ctx, hexc('fbf6ea'), 5)
    ctx.restore()

def lemon_half(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.arc(0, 0, 46, 0, 2 * math.pi); fill_stroke(ctx, hexc('f7e04a'), 6)
    ctx.arc(0, 0, 36, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('fff3a6')); ctx.fill()
    ctx.set_source_rgba(*hexc('e8c92a'), 0.8); ctx.set_line_width(3)
    for k in range(8):
        a = k * math.pi / 4; ctx.move_to(0, 0); ctx.line_to(math.cos(a) * 34, math.sin(a) * 34); ctx.stroke()
    ctx.restore()

def board(ctx, x, y):
    rrect(ctx, x - 300, y - 40, 600, 80, 24); fill_stroke(ctx, hexc('d9a066'), 6)
    ctx.arc(x + 255, y, 12, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()

def airfryer(ctx, x, y, t, basket_out=0.0, temp=None, timer=None, shake=0.0, on=0.0):
    """airfryer com cesto que sai pela frente (basket_out 0..1)"""
    ctx.save(); ctx.translate(x + math.sin(t * 50) * 8 * shake, y)
    rrect(ctx, -190, -420, 380, 420, 70); fill_stroke(ctx, hexc('2c2c34'), 7)
    rrect(ctx, -120, -390, 240, 90, 22); fill_stroke(ctx, hexc('111118'), 5)
    if temp is not None:
        text_c(ctx, temp, -55, -330, 38, hexc('ff7a3d') if on else hexc('555555'))
    if timer is not None:
        text_c(ctx, timer, 55, -330, 38, hexc('6cf2a5') if on else hexc('555555'))
    if on:
        ctx.set_source_rgba(1, 0.55, 0.2, 0.35 + 0.15 * math.sin(t * 6)); rrect(ctx, -150, -280, 300, 30, 12); ctx.fill()
    # cesto
    bx = 150 * basket_out
    ctx.save(); ctx.translate(bx * 0.0, 60 * basket_out)
    rrect(ctx, -170, -240, 340, 230, 40); fill_stroke(ctx, hexc('3a3a44'), 6)
    rrect(ctx, -60, -150, 120, 40, 18); fill_stroke(ctx, hexc('1c1c22'), 5)   # alça
    ctx.restore()
    ctx.restore()

def basket_food(ctx, x, y, t, cooked, seed=0, jumpy=0.0):
    rnd = random.Random(seed)
    for i in range(16):
        px = x + rnd.uniform(-130, 130); py = y + rnd.uniform(-30, 20) - abs(math.sin(t * 14 + i)) * 40 * jumpy
        k = i % 4
        if k == 0: chicken(ctx, px, py, 0.8, cooked, seed=i)
        elif k == 1: carrot_slice(ctx, px, py, 0.7, cooked)
        elif k == 2: zucchini(ctx, px, py, 0.7, cooked, rot=rnd.uniform(-0.5, 0.5))
        else: floret(ctx, px, py, 0.7, cooked, rot=rnd.uniform(-0.5, 0.5))

def badge(ctx, x, y, text, p, col=None):
    if p <= 0: return
    q = back_out(clamp(p / 0.25))
    ctx.save(); ctx.translate(x, y); ctx.scale(q, q); ctx.rotate(0.06)
    font(ctx, 54); w = ctx.text_extents(text).x_advance + 60
    rrect(ctx, -w / 2, -48, w, 74, 37); fill_stroke(ctx, col or hexc('6cd3ff'), 6)
    text_c(ctx, text, 0, 6, 54, INK); ctx.restore()

# ================================================================ cenas
def s_intro(ctx, t, T):
    draw_bg(ctx, t)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 330); ctx.scale(p, p); ctx.rotate(-0.04)
    text_c(ctx, "FRANGO COM", 0, 0, 120, RED, outline=(1, 1, 1), ow=24)
    text_c(ctx, "LEGUMES", 0, 120, 120, GREEN, outline=(1, 1, 1), ow=24)
    text_c(ctx, "NA AIRFRYER", 0, 220, 84, ORANGE, outline=(1, 1, 1), ow=20)
    ctx.restore()
    q = back_out(clamp((t - 0.4) / 0.5))
    if q > 0:
        ctx.save(); ctx.translate(540, 1000 - abs(math.sin(t * 3)) * 20); ctx.scale(0.55 * q, 0.55 * q)
        airfryer(ctx, 0, 0, t, temp="200°", timer="20:00", on=1); ctx.restore()
    s0, d0, e0 = Ln("intro", 0); s1, d1, e1 = Ln("intro", 1); s2, d2, e2 = Ln("intro", 2); s3, d3, e3 = Ln("intro", 3); s4 = Ln("intro", 4)[0]
    fight = s3 - 0.1 < t < s4 + 1.5
    draw_ovinho(ctx, lerp(-200, HOST_O, ease_out(t / 0.7)), FLOOR, t, 'scared' if t > s4 - 0.2 else 'happy',
                talk=speaking("intro", t, "ovinho"), jump=abs(math.sin(t * 7)) * 50 if t < e0 else 0,
                wave_arm=t < e0, cover_eyes=t > s4, sweat=fight)
    ce = ease_out((t - (s1 - 0.6)) / 0.6) if t > s1 - 0.6 else 0
    if ce > 0:
        draw_canela(ctx, lerp(W + 200, HOST_C, ce), FLOOR, t, 'shout' if speaking("intro", t, "canela") and t > s3 else 'diva',
                    talk=speaking("intro", t, "canela"), pose='point' if fight else 'hip', shake=1 if s3 < t < e3 else 0,
                    spin=clamp(1 - (t - s1 + 0.6) / 0.7))
    cin = ease_out((t - (s2 - 0.5)) / 0.5) if t > s2 - 0.5 else 0
    if cin > 0:
        for k in range(6):
            a = t * 3 + k
            if t < e2: sparkle(ctx, 545 + 140 * math.cos(a), FLOOR - 250 + 120 * math.sin(a), 18, 0.8)
        draw_cenoura(ctx, lerp(545, 545, cin), FLOOR - (1 - cin) * -500, t, 0.95, 'smug' if t > e2 else 'diva',
                     talk=speaking("intro", t, "cenoura"), jump=abs(math.sin(t * 6)) * 30 if fight else 0,
                     shake=1 if s3 < t < s4 + 1 else 0)
    if fight:   # faíscas de rivalidade
        for k in range(5):
            ph = (t * 3 + k * 0.2) % 1
            star(ctx, 700 - 40 * ph + k * 6, FLOOR - 330 - 60 * math.sin(ph * math.pi), 14 * (1 - ph) + 4)
    draw_dialogue(ctx, "intro", t)

INGR = ["500 g de peito de frango em cubos", "1 cenoura", "1 abobrinha", "1 brócolis pequeno",
        "2 dentes de alho", "Suco de ½ limão", "1 colher (sopa) de azeite", "Sal, páprica e orégano"]

def s_ingr(ctx, t, T):
    draw_bg(ctx, t)
    p = ease_out(t / 0.45)
    np_ = narr_progress("ingr", t)
    ctx.save(); ctx.translate(0, (1 - p) * -900)
    rrect(ctx, 70, 180, W - 140, 960, 40); fill_stroke(ctx, (1, 1, 1), 7)
    font(ctx, 40); pw = ctx.text_extents("INGREDIENTES").x_advance + 70
    rrect(ctx, W / 2 - pw / 2, 150, pw, 70, 35); fill_stroke(ctx, RED, 6)
    text_c(ctx, "INGREDIENTES", W / 2, 200, 40, (1, 1, 1))
    for i, item in enumerate(INGR):
        ti = i / len(INGR) * 0.93
        q = back_out(clamp((np_ - ti) / 0.05)) if t > Ln("ingr", 0)[0] else 0
        if q <= 0: continue
        y = 300 + i * 100
        if ti <= np_ < ti + 0.93 / len(INGR):
            ctx.set_source_rgba(*hexc('ffd84d'), 0.6); rrect(ctx, 110, y - 58, W - 220, 80, 20); ctx.fill()
        ctx.save(); ctx.translate(140, y - 16); ctx.scale(q, q)
        ctx.new_path(); ctx.arc(0, 0, 26, 0, 2 * math.pi); fill_stroke(ctx, GOLD, 5)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.move_to(-12, 0); ctx.line_to(-3, 10); ctx.line_to(14, -10); ctx.stroke()
        ctx.restore()
        font(ctx, 44); ctx.set_source_rgba(*INK, clamp(q)); ctx.move_to(190, y); ctx.show_text(item)
    ctx.restore()
    s1, d1, e1 = Ln("ingr", 1); s2 = Ln("ingr", 2)[0]; s3 = Ln("ingr", 3)[0]
    pop = back_out(clamp((t - (s1 - 0.5)) / 0.4)) if t > s1 - 0.5 else 0
    if pop > 0:
        draw_brocolis(ctx, 560, FLOOR + 10, t, 0.85 * pop, 'proud' if t < e1 + 0.3 else 'happy', talk=speaking("ingr", t, "brocolis"),
                      jump=abs(math.sin(t * 7)) * 40 if s1 < t < e1 else 0)
    sad = t > s2
    draw_ovinho(ctx, HOST_O - 20, FLOOR, t, 'scared' if sad else 'happy', talk=speaking("ingr", t, "ovinho"),
                sweat=sad, wave_arm=s2 < t < s3)
    draw_canela(ctx, HOST_C + 30, FLOOR, t, 'smug' if t > s3 else 'diva', talk=speaking("ingr", t, "canela"),
                pose='point' if t > s3 else 'hip')
    draw_dialogue(ctx, "ingr", t)

def s_season(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 1", "Tempere o frango: alho, limão, sal, páprica e orégano")
    n0, nd, ne = Ln("season", 0); s1, d1, e1 = Ln("season", 1); s2 = Ln("season", 2)[0]
    np_ = narr_progress("season", t)
    chick = [clamp((np_ - (0.0 + k * 0.03)) / 0.1) for k in range(8)]
    gar = [clamp((np_ - (0.18 + k * 0.08)) / 0.1) for k in range(2)]
    lem = clamp((np_ - 0.38) / 0.15)
    spice = clamp((np_ - 0.55) / 0.2)
    props_on(ctx)
    bowl_lvl(ctx, 500, 850, hexc('f6d9c4'), 0)
    rnd = random.Random(2)
    for k, c in enumerate(chick):
        if c <= 0: continue
        tx, ty = 420 + (k % 4) * 55, 800 + (k // 4) * 30
        x, y = hop(c, (1150, 820), (tx, ty), 220) if c < 1 else (tx, ty)
        chicken(ctx, x, y, 0.9, 0, seed=k)
    for k, g in enumerate(gar):
        if 0 < g < 1:
            x, y = hop(g, (-80, 760), (500, 800), 200); garlic(ctx, x, y, 0.9)
    if 0 < lem < 1 or (lem >= 1 and t < e1):
        squeeze = math.sin(clamp(lem) * math.pi * 4) * 0.2
        lemon_half(ctx, 680, 640, 1.0 + squeeze, rot=2.6)
        if 0.2 < lem < 0.9:
            for k in range(6):
                ph = (t * 3 + k / 6) % 1
                ctx.arc(lerp(650, 520, ph), 680 + 140 * ph * ph, 6, 0, 2 * math.pi); ctx.set_source_rgba(*hexc('fff07a'), 0.9); ctx.fill()
    if 0 < spice < 1:
        for k, col in enumerate((hexc('c4471f'), hexc('5f8a3a'), (1, 1, 1))):
            ctx.save(); ctx.translate(420 + k * 90, 600); ctx.rotate(2.5)
            rrect(ctx, -22, -50, 44, 90, 10); fill_stroke(ctx, col, 4); ctx.restore()
        powder(ctx, t, n0 + nd * 0.55, n0 + nd * 0.75, (500, 620), (500, 820), n=40, seed=2, spread=70)
    ctx.restore()
    if s1 - 0.4 < t < e1:   # esguicho de limão no olho do Ovinho
        k = clamp((t - (s1 - 0.4)) / 0.35)
        stream(ctx, 700, 720, lerp(700, HOST_O + 40, k), lerp(720, FLOOR - 230, k), hexc('fff07a'), 10, 0.9)
    nc = sum(1 for c in chick if c >= 1)
    if nc and np_ < 0.18: counter(ctx, 1, 0, "500 g DE FRANGO", (t - n0) * 2)
    elif 0.18 <= np_ < 0.38: counter(ctx, sum(1 for g in gar if g > 0.5), 2, "DENTES DE ALHO", (t - n0 - nd * 0.18) * 2)
    elif 0.38 <= np_ < 0.55: counter(ctx, 1, 0, "½ LIMÃO", (t - n0 - nd * 0.38) * 2)
    elif 0.55 <= np_ < 0.8: counter(ctx, 1, 0, "SAL + PÁPRICA + ORÉGANO", (t - n0 - nd * 0.55) * 2)
    if np_ > 0.82 and t < s1: badge(ctx, 540, 1060, "10 MIN PEGANDO GOSTO", (t - n0 - nd * 0.82) * 2, hexc('ffd84d'))
    hit = s1 - 0.05 < t < e1 + 0.6
    draw_ovinho(ctx, HOST_O, FLOOR, t, 'shock' if hit else 'happy', talk=speaking("season", t, "ovinho"),
                cover_eyes=hit, shake=1 if hit else 0, jump=abs(math.sin(t * 9)) * 60 if s1 < t < e1 else 0, sweat=hit)
    draw_canela(ctx, HOST_C, FLOOR, t, 'laugh' if t > s2 else 'diva', talk=speaking("season", t, "canela"),
                pose='point' if t > s2 else 'hip')
    draw_dialogue(ctx, "season", t)

def s_cut(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 2", "Cenoura em rodelas, abobrinha em meia-lua, brócolis em buquinhos")
    n0, nd, ne = Ln("cut", 0); s1, d1, e1 = Ln("cut", 1); s2, d2, e2 = Ln("cut", 2); s3, d3, e3 = Ln("cut", 3); s4, d4, e4 = Ln("cut", 4)
    np_ = narr_progress("cut", t)
    chop = clamp((np_ - 0.05) / 0.35)
    zuc = clamp((np_ - 0.45) / 0.25)
    flo = clamp((np_ - 0.72) / 0.25)
    props_on(ctx)
    board(ctx, 540, 880)
    nsl = int(chop * 8)
    for k in range(nsl):   # rodelas com carinha assustada
        carrot_slice(ctx, 300 + k * 62, 820 - abs(math.sin(t * 6 + k)) * 10, 0.9, face=True, t=t,
                     mood='shock' if t < e1 + 0.5 else 'happy', seed=k)
    for k in range(int(zuc * 5)):
        zucchini(ctx, 340 + k * 80, 860, 0.9)
    for k in range(int(flo * 4)):
        floret(ctx, 680 + k * 60, 850, 0.9)
    if 0 < chop < 1:
        ph = (t * 3) % 1
        knife(ctx, 300 + nsl * 62 + 40, 700 + 90 * math.sin(ph * math.pi), 0.0)
    ctx.restore()
    if nsl and np_ < 0.45: counter(ctx, nsl, 8, "RODELAS", (t - n0) * 2)
    elif 0.45 <= np_ < 0.72: counter(ctx, max(1, int(zuc * 5)), 5, "MEIAS-LUAS", (t - n0 - nd * 0.45) * 2)
    elif np_ >= 0.72 and t < s3: counter(ctx, max(1, int(flo * 4)), 4, "BUQUINHOS", (t - n0 - nd * 0.72) * 2)
    # Dona Cenoura (protesta) e Brócolis (joga o buquê)
    scream = s1 - 0.1 < t < e1 + 0.4
    draw_cenoura(ctx, 470, FLOOR + 10, t, 0.8, 'shock' if scream else 'diva', talk=speaking("cut", t, "cenoura"),
                 shake=1 if scream else 0, jump=abs(math.sin(t * 10)) * 50 if scream else 0)
    toss = clamp((t - (s3 + d3 * 0.6)) / 0.9)
    draw_brocolis(ctx, 640, FLOOR + 10, t, 0.75, 'shock' if s2 < t < e2 else 'proud', talk=speaking("cut", t, "brocolis"),
                  florets=1 - 0.4 * clamp(np_ * 1.2 - 0.6), jump=abs(math.sin(t * 8)) * 30 if toss > 0 and toss < 1 else 0)
    if 0 < toss:   # buquê voando até o Ovinho
        bx, by = hop(min(1, toss), (640, FLOOR - 330), (HOST_O + 60, FLOOR - 330), 380)
        floret(ctx, bx, by, 1.4, rot=toss * 9)
        if toss >= 1:
            for k in range(5):
                ph = (t * 1.5 + k / 5) % 1
                star(ctx, HOST_O + math.sin(k * 2 + t) * 80, FLOOR - 400 - ph * 200, 16 * (1 - ph) + 4, hexc('ff7fb6'))
    caught = toss >= 1
    draw_ovinho(ctx, HOST_O, FLOOR, t, 'happy' if caught or t < s1 else 'scared', talk=speaking("cut", t, "ovinho"),
                jump=abs(math.sin(t * 7)) * 80 if caught else 0, wave_arm=caught, sweat=s1 < t < s3)
    draw_canela(ctx, HOST_C, FLOOR, t, 'laugh' if t > s3 else 'diva', talk=speaking("cut", t, "canela"),
                pose='point' if s3 < t < e3 else 'hip')
    draw_dialogue(ctx, "cut", t)

def s_mix(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 3", "Tudo na tigela com 1 colher de azeite. Misture")
    n0, nd, ne = Ln("mix", 0); s1, d1, e1 = Ln("mix", 1); s2 = Ln("mix", 2)[0]
    np_ = narr_progress("mix", t)
    groups = [clamp((np_ - (0.05 + k * 0.12)) / 0.12) for k in range(4)]
    oil = clamp((np_ - 0.55) / 0.2)
    stir = np_ > 0.75 or t > ne
    props_on(ctx)
    bowl_lvl(ctx, 540, 860, hexc('e9c79a'), 0)
    rnd = random.Random(4)
    for k, g in enumerate(groups):
        if g <= 0: continue
        for i in range(4):
            tx = 420 + i * 70 + (k % 2) * 30; ty = 810 - k * 12 + (math.sin(t * 12 + i + k) * 8 if stir else 0)
            x, y = hop(g, (1150 - k * 80, 700), (tx, ty), 200) if g < 1 else (tx, ty)
            if k == 0: chicken(ctx, x, y, 0.85, seed=i)
            elif k == 1: carrot_slice(ctx, x, y, 0.75)
            elif k == 2: zucchini(ctx, x, y, 0.75, rot=0.3 * i)
            else: floret(ctx, x, y, 0.75, rot=-0.2 * i)
    if 0 < oil < 1:
        bottle(ctx, 760, 640, -1.6 * math.sin(clamp(oil / 0.3) * math.pi / 2), col=hexc('c9d84a'), label="AZEITE")
        ctx.save(); ctx.translate(620, 700); ctx.rotate(-0.4)   # colher medidora
        ellipse(ctx, 0, 0, 40, 22); fill_stroke(ctx, hexc('d7dbe2'), 5); rrect(ctx, 30, -8, 110, 16, 8); fill_stroke(ctx, hexc('d7dbe2'), 4)
        ctx.restore()
        if oil > 0.3:
            ph = (t * 2) % 1; ctx.arc(600, 720 + ph * 90, 9, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('d8c84a')); ctx.fill()
    if stir: spoon(ctx, 540, 820, t) if "spoon" in globals() else whisk(ctx, 540, 820, t)
    ctx.restore()
    ng = sum(1 for g in groups if g >= 1)
    lab = ["FRANGO", "CENOURA", "ABOBRINHA", "BRÓCOLIS"]
    if ng and np_ < 0.55: counter(ctx, ng, 4, lab[ng - 1], (t - n0) * 2)
    elif 0.55 <= np_ and t < s1: counter(ctx, 1, 0, "SÓ 1 COLHER DE AZEITE", (t - n0 - nd * 0.55) * 2)
    shock = s1 - 0.1 < t < e1 + 0.3
    draw_ovinho(ctx, HOST_O, FLOOR, t, 'shock' if shock else 'happy', talk=speaking("mix", t, "ovinho"),
                shake=1 if shock else 0, jump=abs(math.sin(t * 6)) * 40 if t > s2 + 0.8 else 0, wave_arm=t > s2 + 0.8)
    draw_canela(ctx, HOST_C, FLOOR, t, 'smug' if t > s2 else 'diva', talk=speaking("mix", t, "canela"),
                pose='kiss' if t > s2 + 1.2 else ('point' if t > s2 else 'hip'))
    if t > s2 + 1.2:
        for k in range(4):
            ph = (t * 1.2 + k / 4) % 1
            star(ctx, HOST_C - 80 - ph * 200, FLOOR - 380 - ph * 120, 14 * (1 - ph) + 4, hexc('ff7fb6'))
    draw_dialogue(ctx, "mix", t)

def s_air(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 4", "Airfryer preaquecida: 200 °C por 20 min. Chacoalhe na metade")
    n0, nd, ne = Ln("air", 0); s1, d1, e1 = Ln("air", 1); s2, d2, e2 = Ln("air", 2); s3, d3, e3 = Ln("air", 3)
    np_ = narr_progress("air", t)
    pre = clamp((np_ - 0.05) / 0.2)          # preaquecendo
    load = clamp((np_ - 0.25) / 0.2)         # comida entra no cesto
    # tempo do timer: 20:00 até 10:00 durante as falas da sauna/bronzeado; chacoalho na fala do Ovinho; depois até 00:00
    if t < s1: mins = 20.0
    elif t < s3: mins = 20 - 10 * clamp((t - s1) / (s3 - s1))
    elif t < e3: mins = 10
    else: mins = max(0, 10 - 10 * clamp((t - e3) / max(0.5, T - e3 - 0.6)))
    shaking = s3 - 0.1 < t < e3 + 0.3
    out = 1 if (np_ < 0.45 and np_ > 0.2) or shaking else (1 - clamp((np_ - 0.45) / 0.08) if np_ < 0.6 else 0)
    cooked = clamp((20 - mins) / 20)
    timer = f"{int(mins):02d}:{int((mins % 1) * 60):02d}"
    props_on(ctx)
    ctx.save(); ctx.translate(540, 960); ctx.scale(0.95, 0.95)
    airfryer(ctx, 0, 0, t, basket_out=out, temp="200°", timer=timer, on=pre > 0.5, shake=1 if shaking else 0)
    ctx.restore()
    if out > 0.5:   # comida aparecendo no cesto aberto
        basket_food(ctx, 540, 840 + 50 * out, t, cooked, seed=7, jumpy=1 if shaking else 0)
    if 0 < load < 1:
        bowl_lvl(ctx, 830, 640, hexc('e9c79a'), 0.8, w=180)
        for k in range(3):
            ph = (load * 3 + k / 3) % 1
            chicken(ctx, lerp(800, 560, ph), 640 + 160 * ph - math.sin(ph * math.pi) * 120, 0.7, seed=k)
    if pre > 0.5 and not shaking:
        steam(ctx, 540, 520, t, 3, 0.4)
    ctx.restore()
    if np_ < 0.25 and pre > 0: counter(ctx, 1, 0, "PREAQUECER 200 °C", (t - n0) * 2)
    elif s1 <= t < s3: counter(ctx, 1, 0, timer, (t - s1) * 2)
    if shaking:
        q = back_out(clamp((t - s3) / 0.3))
        ctx.save(); ctx.translate(540, 560); ctx.scale(q, q); ctx.rotate(math.sin(t * 30) * 0.05)
        text_c(ctx, "CHACOALHA!", 0, 0, 110, RED, outline=(1, 1, 1), ow=20); ctx.restore()
    # personagens: brócolis relaxa, cenoura bronzeia, todo mundo treme no chacoalho
    draw_brocolis(ctx, 450, FLOOR + 10, t, 0.62, 'relax' if s1 < t < s3 else ('shock' if shaking else 'happy'),
                  talk=speaking("air", t, "brocolis"), shake=1 if shaking else 0)
    draw_cenoura(ctx, 640, FLOOR + 10, t, 0.7, 'smug' if t > s2 else 'diva', talk=speaking("air", t, "cenoura"),
                 tan=clamp((t - s2) / 1.5), shades=clamp((t - s2) / 0.5), shake=1 if shaking else 0)
    draw_ovinho(ctx, HOST_O - 20, FLOOR, t, 'shock' if shaking else 'happy', talk=speaking("air", t, "ovinho"),
                shake=1 if shaking else 0, jump=abs(math.sin(t * 12)) * 60 if shaking else 0, fan=s1 < t < s3, sweat=pre > 0.5)
    draw_canela(ctx, HOST_C + 30, FLOOR, t, 'shout' if shaking else 'diva', talk=False, pose='hip', shake=1 if shaking else 0)
    draw_dialogue(ctx, "air", t)

def s_end(ctx, t, T):
    draw_bg(ctx, t)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 330); ctx.scale(p, p); ctx.rotate(-0.04)
    text_c(ctx, "RECEITA PRONTA!", 0, 0, 104, RED, outline=(1, 1, 1), ow=24)
    q = back_out(clamp((t - 0.5) / 0.5))
    ctx.scale(q, q); text_c(ctx, "Frango com legumes", 0, 100, 64, GREEN, outline=(1, 1, 1), ow=18)
    text_c(ctx, "para sua festa", 0, 170, 56, ORANGE, outline=(1, 1, 1), ow=16); ctx.restore()
    s0, d0, e0 = Ln("end", 0); s1, d1, e1 = Ln("end", 1); s2 = Ln("end", 2)[0]
    props_on(ctx)
    ellipse(ctx, 540, 880, 300, 64); fill_stroke(ctx, (1, 1, 1), 6)
    ellipse(ctx, 540, 870, 250, 46); ctx.set_source_rgb(*hexc('f3efe6')); ctx.fill()
    rnd = random.Random(12)
    for i in range(22):
        q = back_out(clamp((t - 0.2 - i * 0.04) / 0.3))
        if q <= 0: continue
        px = 540 + rnd.uniform(-200, 200); py = 860 + rnd.uniform(-30, 20) - (1 - q) * 300 - abs(math.sin(t * 6 + i)) * 6
        k = i % 4
        if k == 0: chicken(ctx, px, py, 0.95, 1, seed=i)
        elif k == 1: carrot_slice(ctx, px, py, 0.85, 1)
        elif k == 2: zucchini(ctx, px, py, 0.85, 1, rot=rnd.uniform(-0.5, 0.5))
        else: floret(ctx, px, py, 0.85, 1, rot=rnd.uniform(-0.5, 0.5))
    for i in range(8):
        a = 0.5 + 0.5 * math.sin(t * 6 + i * 1.3); ang = i / 8 * 2 * math.pi
        sparkle(ctx, 540 + 330 * math.cos(ang), 820 + 160 * math.sin(ang), 24 * a + 8, a)
    steam(ctx, 540, 720, t, 2, 0.4)
    ctx.restore()
    hug = t > s1 - 0.1   # as duas divas se abraçam (empate!)
    hx = ease_out((t - s1 + 0.1) / 0.6) if hug else 0
    draw_brocolis(ctx, 420, FLOOR + 10, t, 0.6, 'happy', jump=abs(math.sin(t * 6 + 1)) * 40)
    draw_cenoura(ctx, lerp(560, 690, hx), FLOOR + 10, t, 0.75, 'happy_closed' if hug else 'diva', talk=speaking("end", t, "cenoura"),
                 tan=1, shades=1 - hx, jump=abs(math.sin(t * 5)) * 30, rot=-0.15 * hx)
    draw_ovinho(ctx, HOST_O - 20, FLOOR, t, 'happy', talk=speaking("end", t, "ovinho"), jump=abs(math.sin(t * 5)) * 50, wave_arm=True)
    cl = speaking("end", t, "canela")
    draw_canela(ctx, HOST_C + 20 - 40 * hx, FLOOR, t, 'laugh' if hug else 'diva', talk=cl, pose='kiss' if cl else 'hip',
                jump=abs(math.sin(t * 5 + 1)) * 30)
    if hug:
        for k in range(6):
            ph = (t * 1.2 + k / 6) % 1
            star(ctx, 780 + math.sin(k * 2 + t) * 90, FLOOR - 420 - ph * 220, 18 * (1 - ph) + 5, hexc('ff7fb6'))
    draw_dialogue(ctx, "end", t)

def spoon(ctx, x, y, t, speed=10):
    a = math.sin(t * speed) * 0.4
    ctx.save(); ctx.translate(x + 60 * math.sin(t * speed), y); ctx.rotate(a * 0.3 + 0.25)
    rrect(ctx, -9, -300, 18, 260, 9); fill_stroke(ctx, hexc('c98a3a'), 5)
    ellipse(ctx, 0, -30, 34, 46); fill_stroke(ctx, hexc('c98a3a'), 5)
    ctx.restore()

SCENE_FUNCS = {"intro": s_intro, "ingr": s_ingr, "season": s_season, "cut": s_cut, "mix": s_mix, "air": s_air, "end": s_end}

def sfx_events(Ln, starts, T):
    ev = [dict(sfx="pop", t=max(0, starts[n] - 0.12), gain=0.5) for n in ORDER[1:]]
    ev.append(dict(sfx="sparkle", t=Ln("intro", 1)[0] - 0.5, gain=0.5))
    ev.append(dict(sfx="sparkle", t=Ln("intro", 2)[0] - 0.4, gain=0.6))
    n0, nd, _ = Ln("ingr", 0)
    ev += [dict(sfx="pop", t=n0 + nd * (i / 8 * 0.93), gain=0.35) for i in range(8)]
    ev.append(dict(sfx="pop", t=Ln("ingr", 1)[0] - 0.4, gain=0.6))
    n0, nd, _ = Ln("season", 0)
    ev += [dict(sfx="plop", t=n0 + nd * (k * 0.03 + 0.1), gain=0.35, kind="peak") for k in range(0, 8, 2)]
    ev += [dict(sfx="pop", t=n0 + nd * (0.18 + k * 0.08 + 0.08), gain=0.45) for k in range(2)]
    ev.append(dict(sfx="trip", t=Ln("season", 1)[0], gain=0.5))
    n0, nd, _ = Ln("cut", 0)
    ev.append(dict(sfx="chop", t=n0 + nd * 0.05, gain=0.7, maxlen=nd * 0.35))
    ev.append(dict(sfx="chop", t=n0 + nd * 0.45, gain=0.6, maxlen=nd * 0.25))
    s3, d3, _ = Ln("cut", 3)
    ev.append(dict(sfx="sparkle", t=s3 + d3 * 0.6 + 0.9, gain=0.7))
    n0, nd, _ = Ln("mix", 0)
    ev += [dict(sfx="plop", t=n0 + nd * (0.05 + k * 0.12 + 0.1), gain=0.45, kind="peak") for k in range(4)]
    n0, nd, _ = Ln("air", 0)
    ev.append(dict(sfx="sizzle", t=n0 + nd * 0.5, gain=0.18, kind="bed", dur=T["air"] - nd * 0.5 - 0.6))
    s3, d3, e3 = Ln("air", 3)
    ev.append(dict(sfx="trip", t=s3, gain=0.6))
    ev.append(dict(sfx="sparkle", t=Ln("end", 1)[0], gain=0.5))
    ev.append(dict(sfx="sparkle", t=starts["end"] + 0.2, gain=0.5))
    return ev
