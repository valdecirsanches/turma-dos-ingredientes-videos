"""EPISÓDIO TESTE: Churros caseiro (receita no estilo do canal Receitas de Pai, refeita do nosso jeito).
Turma animada: Ovinho, Dona Canela (narra) e Leite Condensado. Título enfático fixo no topo (TOP_BANNER)."""

if "draw_bg" in globals():   # reaproveita os utensílios do episódio de referência (só quando o motor está carregado)
    _ns = dict(globals())
    _rb = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "episodes", "rabanada.py")
    exec(compile(open(_rb, encoding="utf-8").read(), _rb, "exec"), globals())

TITLE = "Churros para sua festa"
TOP_BANNER = "O CHURROS MAIS FÁCIL DO MUNDO!"
ORDER = ["intro", "ingr", "boil", "flour", "eggs", "fry", "sugar", "fill", "end"]
PAD = 0.6
SCRIPT = {
    "intro": [("ovinho", "Hoje tem CHURROS!!", 0.8),
              ("canela", "Churros com CANELA? Finalmente um episódio sobre MIM!", 0.6),
              ("ovinho", "E quantos ovos leva?", 0.3),
              ("canela", "Quatro, querido.", 0.3),
              ("ovinho", "QUATRO?! É a família INTEIRA!", 0.2)],
    "ingr":  [("narr", "Você vai precisar de: uma xícara e meia de farinha de trigo, 350 ml de leite, uma colher e meia de manteiga, três colheres de açúcar, uma colher de chá de baunilha, quatro ovos, óleo para fritar, e açúcar com canela.", 0.6),
              ("ovinho", "Quatro ovos... vou ligar pra minha mãe!", 0.4),
              ("canela", "Liga não, meu bem. Ela tá na caixinha da geladeira.", 0.3)],
    "boil":  [("narr", "Numa panela, coloque o leite, a manteiga, o açúcar e a baunilha. Leve ao fogo médio até ferver.", 0.5),
              ("ovinho", "Uii, banho quentinho! Posso entrar?", 0.4),
              ("canela", "Pode... se quiser sair OVO COZIDO.", 0.3)],
    "flour": [("narr", "Despeje toda a farinha de uma vez e mexa sem parar, uns dois minutos, até virar uma massa lisinha.", 0.5),
              ("ovinho", "SOCORRO! Virei FANTASMA!", 0.4),
              ("canela", "Fantasma nada. Agora você é ovo EMPANADO.", 0.3)],
    "eggs":  [("narr", "Deixe amornar e junte os ovos aos poucos, um por um, mexendo até a massa ficar bem uniforme.", 0.5),
              ("ovinho", "Um... dois... três... QUATRO! TIA! PRIMO! VOVÓ!", 0.3),
              ("canela", "Calma! É por uma causa nobre: CHURROS!", 0.3),
              ("ovinho", "Então... eles viraram... SOBREMESA?", 0.2)],
    "fry":   [("narr", "Coloque a massa num saco de confeitar com bico de estrela. Com o óleo bem quente, aperte direto na panela, corte com a tesoura e frite até dourar.", 0.5),
              ("ovinho", "Eles tão dançando ou tão fritando?", 0.4),
              ("canela", "Os dois. Igualzinho você no casamento da sua prima.", 0.3)],
    "sugar": [("narr", "Escorra no papel e passe ainda quente no açúcar com canela. A parte mais importante... EU.", 0.5),
              ("canela", "Chuva de CANELA! Brilha, estrela!", 0.3),
              ("ovinho", "ATCHIM! Virei ovo de PADARIA!", 1.0),
              ("canela", "Saúde, querido. E beleza, que é comigo.", 0.3)],
    "fill":  [("narr", "Pra rechear, use doce de leite, brigadeiro ou o que a família gostar.", 0.5),
              ("leite", "Doce de leite é meu PRIMO! A família reunida!", 0.4),
              ("ovinho", "Não chora, Leite! Senão o churros fica molhado!", 0.3),
              ("leite", "É choro de ALEGRIA, gente!", 0.3)],
    "end":   [("ovinho", "Segue o canal! Daqui a dois dias tem mais receita!", 0.8),
              ("canela", "E dá like na estrela aqui... e no churros também.", 0.2)],
}

GUEST_BUB = {"fill": ((640, 600), (720, 820)), "end": ((540, 600), (540, 700))}

# ---------------------------------------------------------------- utensílios deste episódio
def saucepan(ctx, x, y, t, level, col, boil=0.0, w=230):
    """panela funda: conteúdo sobe com level; boil>0 faz bolhas"""
    rrect(ctx, x + w - 20, y - 150, 220, 36, 18); fill_stroke(ctx, hexc('3a3a44'), 6)
    ctx.move_to(x - w, y - 170); ctx.line_to(x + w, y - 170); ctx.line_to(x + w - 16, y); ctx.curve_to(x + w - 30, y + 30, x - w + 30, y + 30, x - w + 16, y)
    ctx.close_path(); fill_stroke(ctx, hexc('9aa3ae'), 7)
    ellipse(ctx, x, y - 170, w, 40); fill_stroke(ctx, hexc('5b6470'), 7)
    if level > 0:
        ellipse(ctx, x, y - 170 + 8 * (1 - level), (w - 14), 32); ctx.set_source_rgb(*col); ctx.fill()
        if boil > 0:
            rnd = random.Random(int(t * 10))
            for _ in range(int(10 * boil)):
                bx = x + rnd.uniform(-170, 170); by = y - 170 + rnd.uniform(-18, 18)
                ctx.arc(bx, by, rnd.uniform(5, 12), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.set_line_width(3); ctx.stroke()
            steam(ctx, x, y - 230, t, 3, 0.45 * boil)
    ctx.set_source_rgba(1, 1, 1, 0.3); rrect(ctx, x - w + 30, y - 140, 26, 110, 13); ctx.fill()

def dough(ctx, x, y, s, t, smooth):
    """massa de churros: de grumosa (smooth 0) para lisinha (1)"""
    rnd = random.Random(5)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 150, 46 + 8 * smooth); fill_stroke(ctx, mix(hexc('f4e6c4'), hexc('f7d98f'), smooth), 6)
    for i in range(int(14 * (1 - smooth))):
        ctx.arc(rnd.uniform(-110, 110), rnd.uniform(-20, 20), rnd.uniform(8, 16), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    if smooth > 0.6:
        ctx.set_source_rgba(1, 1, 1, 0.5); ellipse(ctx, -40, -14, 40, 8); ctx.fill()
    ctx.restore()

def spoon(ctx, x, y, t, speed=10):
    a = math.sin(t * speed) * 0.4
    ctx.save(); ctx.translate(x + 60 * math.sin(t * speed), y); ctx.rotate(a * 0.3 + 0.25)
    rrect(ctx, -9, -300, 18, 260, 9); fill_stroke(ctx, hexc('c98a3a'), 5)
    ellipse(ctx, 0, -30, 34, 46); fill_stroke(ctx, hexc('c98a3a'), 5)
    ctx.restore()

def churro(ctx, x, y, L, rot, fried, sugar=0.0, face=None, t=0.0, talk=False, seed=0):
    """palito de churros com estrias; face = mood para dar carinha"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    col = mix(hexc('f4dca0'), hexc('c9802c'), fried)
    rrect(ctx, -L / 2, -26, L, 52, 26); fill_stroke(ctx, col, 6)
    ctx.set_source_rgba(*mix(col, INK, 0.35), 0.8); ctx.set_line_width(4)
    for k in (-12, 0, 12):
        ctx.move_to(-L / 2 + 22, k); ctx.line_to(L / 2 - 22, k); ctx.stroke()
    if sugar > 0:
        rnd = random.Random(seed)
        for i in range(int(40 * sugar)):
            ctx.set_source_rgb(*(hexc('8a4a1b') if i % 3 == 0 else (1, 1, 1)))
            ctx.arc(rnd.uniform(-L / 2 + 10, L / 2 - 10), rnd.uniform(-22, 22), 3, 0, 2 * math.pi); ctx.fill()
    if face:
        bl = blink_at(t, seed)
        eye(ctx, -L / 2 + 50, -4, 0.55, bl); eye(ctx, -L / 2 + 84, -4, 0.55, bl)
        mouth(ctx, -L / 2 + 67, 14, 0.5, face, talk)
    ctx.restore()

def piping_bag(ctx, x, y, squeeze, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.1)
    sq = 1 - 0.18 * squeeze
    ctx.move_to(-90 * sq, -260); ctx.curve_to(-110 * sq, -150, -40, -40, -16, 0); ctx.line_to(16, 0)
    ctx.curve_to(40, -40, 110 * sq, -150, 90 * sq, -260); ctx.close_path()
    fill_stroke(ctx, hexc('e9f3ff'), 6)
    ctx.move_to(-70 * sq, -200); ctx.curve_to(-70 * sq, -120, -30, -40, -12, -10); ctx.line_to(12, -10)
    ctx.curve_to(30, -40, 70 * sq, -120, 70 * sq, -200); ctx.close_path(); ctx.set_source_rgba(*hexc('f7d98f'), 0.9); ctx.fill()
    # bico de estrela
    ctx.move_to(-20, 0); ctx.line_to(20, 0); ctx.line_to(10, 40); ctx.line_to(-10, 40); ctx.close_path(); fill_stroke(ctx, hexc('c8ccd4'), 5)
    ctx.restore()

def scissors(ctx, x, y, open_):
    ctx.save(); ctx.translate(x, y)
    for sd in (-1, 1):
        ctx.save(); ctx.rotate(sd * (0.08 + 0.35 * open_))
        ctx.move_to(0, 0); ctx.line_to(-150, sd * 6); ctx.line_to(0, sd * 14); ctx.close_path(); fill_stroke(ctx, hexc('d7dbe2'), 4)
        ctx.new_path(); ctx.arc(40, sd * 26, 22, 0, 2 * math.pi); ctx.set_line_width(10); ctx.set_source_rgb(*RED); ctx.stroke()
        ctx.restore()
    ctx.restore()

def flour_bag(ctx, x, y, tilt):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    rrect(ctx, -70, -100, 140, 190, 18); fill_stroke(ctx, (1, 1, 1), 6)
    text_c(ctx, "FARINHA", 0, 10, 26, BLUE); ctx.restore()

def butter(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -50, -28, 100, 56, 10); fill_stroke(ctx, hexc('ffe27a'), 5); ctx.restore()

def vanilla(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -22, -60, 44, 100, 12); fill_stroke(ctx, hexc('6b3d1f'), 5)
    rrect(ctx, -12, -84, 24, 26, 6); fill_stroke(ctx, (1, 1, 1), 4)
    rrect(ctx, -18, -30, 36, 34, 6); fill_stroke(ctx, (1, 1, 1), 3)
    ctx.restore()

def dulce_bowl(ctx, x, y):
    ellipse(ctx, x, y + 10, 120, 40); fill_stroke(ctx, (1, 1, 1), 6)
    ellipse(ctx, x, y, 100, 28); ctx.set_source_rgb(*hexc('a5652b')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.4); ellipse(ctx, x - 30, y - 6, 30, 6); ctx.fill()

def flour_cloud(ctx, t, t0, x, y, dur=1.6):
    if not (t0 <= t < t0 + dur): return
    u = (t - t0) / dur
    rnd = random.Random(8)
    for i in range(26):
        a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(60, 420) * ease_out(u * 1.6)
        r = rnd.uniform(40, 90) * (0.6 + u)
        ctx.arc(x + math.cos(a) * d, y + math.sin(a) * d * 0.6 - u * 120, r, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.85 * (1 - u)); ctx.fill()

# ================================================================ cenas
INGR = ["1½ xícara de farinha de trigo", "350 ml de leite", "1½ colher (sopa) de manteiga", "3 colheres (sopa) de açúcar",
        "1 colher (chá) de baunilha", "4 ovos", "Óleo para fritar", "Açúcar + canela"]

def s_intro(ctx, t, T):
    draw_bg(ctx, t)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 360); ctx.scale(p, p); ctx.rotate(-0.04)
    text_c(ctx, "CHURROS", 0, 0, 170, RED, outline=(1, 1, 1), ow=28)
    text_c(ctx, "PARA SUA FESTA", 0, 140, 92, GREEN, outline=(1, 1, 1), ow=22)
    ctx.restore()
    for i in range(5):   # churros dançando
        q = back_out(clamp((t - 0.3 - i * 0.1) / 0.4))
        if q > 0:
            churro(ctx, 220 + i * 160, 700 + math.sin(t * 6 + i) * 20, 220 * q, 1.2 + 0.2 * math.sin(t * 4 + i), 0.9, 1, 'happy', t, seed=i)
    s0, d0, e0 = Ln("intro", 0); s1 = Ln("intro", 1)[0]; s3 = Ln("intro", 3)[0]; s4, d4, e4 = Ln("intro", 4)
    faint = e4 - 0.2
    f = ease_in_out((t - faint) / 0.4) if t > faint else 0
    bounce = abs(math.sin((t - faint) * 9)) * 30 * max(0, 1 - (t - faint) / 0.8) if t > faint + 0.4 else 0
    jump = abs(math.sin(t * 7)) * 50 if t < e0 else 0
    if t < faint:
        m = 'happy' if t < s3 else ('scared' if t < s4 else 'shock')
        draw_ovinho(ctx, lerp(-200, HOST_O, ease_out(t / 0.7)), FLOOR, t, m, talk=speaking("intro", t, "ovinho"),
                    jump=jump, wave_arm=t < e0, shake=1 if t > s4 else 0, sweat=t > s3)
    else:
        draw_ovinho(ctx, HOST_O + 30 * f, FLOOR, t, 'dizzy', rot=1.5 * f, jump=bounce, crack=0.15 + 0.6 * f, hat=0.35 * f)
    ce = ease_out((t - (s1 - 0.6)) / 0.6) if t > s1 - 0.6 else 0
    if ce > 0:
        spin = clamp(1 - (t - s1 + 0.6) / 0.7)
        draw_canela(ctx, lerp(W + 200, HOST_C, ce), FLOOR, t, 'diva' if t < s3 else 'smug', talk=speaking("intro", t, "canela"),
                    pose='hip', spin=spin)
    draw_dialogue(ctx, "intro", t)

def ingr_icon(ctx, i, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if i == 0: flour_bag(ctx, 0, 0, 0)
    elif i == 1: cup(ctx, 0, -10, 0, 1, s=0.7)
    elif i == 2: butter(ctx, 0, 0)
    elif i == 3: sugar_dish(ctx, 0, 20, 1)
    elif i == 4: vanilla(ctx, 0, 0)
    elif i == 5:
        for k in range(4): tiny_egg(ctx, (k - 1.5) * 44, 10, t, 0.36, seed=k)
    elif i == 6: bottle(ctx, 0, 40, 0)
    ctx.restore()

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
        if ti <= np_ < ti + 0.93 / len(INGR) or (i == 5 and t > Ln("ingr", 1)[0]):
            ctx.set_source_rgba(*hexc('ffd84d'), 0.6); rrect(ctx, 110, y - 58, W - 220, 80, 20); ctx.fill()
        ctx.save(); ctx.translate(140, y - 16); ctx.scale(q, q)
        ctx.new_path(); ctx.arc(0, 0, 26, 0, 2 * math.pi); fill_stroke(ctx, GOLD, 5)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.move_to(-12, 0); ctx.line_to(-3, 10); ctx.line_to(14, -10); ctx.stroke()
        ctx.restore()
        font(ctx, 44); ctx.set_source_rgba(*INK, clamp(q)); ctx.move_to(190, y); ctx.show_text(item)
    ctx.restore()
    s1 = Ln("ingr", 1)[0]; s2 = Ln("ingr", 2)[0]
    phone = s1 < t < s2 + 0.3
    draw_ovinho(ctx, HOST_O - 20, FLOOR, t, 'scared' if t > s1 else 'happy', talk=speaking("ingr", t, "ovinho"),
                sweat=t > s1, shake=1 if t > s2 else 0)
    if phone:   # celularzinho na mão do Ovinho
        ctx.save(); ctx.translate(HOST_O + 70, FLOOR - 230); ctx.rotate(0.3)
        rrect(ctx, -22, -40, 44, 80, 10); fill_stroke(ctx, hexc('333344'), 5)
        rrect(ctx, -15, -30, 30, 54, 5); ctx.set_source_rgb(*hexc('8fd3ff')); ctx.fill(); ctx.restore()
    draw_canela(ctx, HOST_C + 30, FLOOR, t, 'smug' if t > s2 else 'diva', talk=speaking("ingr", t, "canela"), pose='hip')
    draw_dialogue(ctx, "ingr", t)

def s_boil(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 1", "Leite + manteiga + açúcar + baunilha: ferver")
    n0, nd, ne = Ln("boil", 0); s1, d1, e1 = Ln("boil", 1); s2 = Ln("boil", 2)[0]
    np_ = narr_progress("boil", t)
    items = [clamp((np_ - (0.08 + k * 0.14)) / 0.12) for k in range(4)]
    level = sum(items) / 4
    fire = clamp((np_ - 0.7) / 0.1); boil = clamp((np_ - 0.85) / 0.15)
    props_on(ctx)
    flames(ctx, 500, 905, t, fire)
    saucepan(ctx, 500, 880, t, level, mix(hexc('fffaf0'), hexc('fbe6b0'), items[2]), boil)
    starts = [(1150, 900), (1150, 760), (1150, 620), (1150, 480)]
    for k, it in enumerate(items):
        if 0 < it < 1:
            x, y = hop(it, starts[k], (500, 700), 240)
            if k == 0: cup(ctx, x, y, -1.2 * it, 1)
            elif k == 1: butter(ctx, x, y, 1.2)
            elif k == 2:
                ctx.save(); ctx.translate(x, y); ctx.rotate(-0.8 * it)
                rrect(ctx, -55, -80, 110, 150, 14); fill_stroke(ctx, (1, 1, 1), 6); text_c(ctx, "AÇÚCAR", 0, 10, 24, BLUE); ctx.restore()
            else: vanilla(ctx, x, y, 1.2)
    ctx.restore()
    nin = sum(1 for it in items if it > 0.5)
    lab = ["LEITE", "MANTEIGA", "AÇÚCAR", "BAUNILHA"]
    if nin and t < s1: counter(ctx, nin, 4, lab[nin - 1], (t - n0) * 2)
    elif boil > 0.3 and t < s1: counter(ctx, 1, 0, "FERVEU!", (t - n0 - nd * 0.85) * 2)
    # Ovinho tenta pular na panela e a Canela segura
    want = s1 - 0.1 < t < s2 + 0.3
    back = ease_out((t - s2) / 0.3) if t > s2 else 0
    xo = HOST_O + (120 * ease_out((t - s1) / 0.6) if want else 0) - 150 * back
    draw_ovinho(ctx, xo, FLOOR, t, 'shock' if t > s2 + 0.2 else 'happy', talk=speaking("boil", t, "ovinho"),
                jump=abs(math.sin(t * 8)) * 40 if want and t < s2 else 0, sweat=t > s2, wave_arm=want and t < s2)
    draw_canela(ctx, HOST_C, FLOOR, t, 'smug' if t > s2 else 'diva', talk=speaking("boil", t, "canela"),
                pose='point' if t > s2 else 'hip')
    draw_dialogue(ctx, "boil", t)

def s_flour(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 2", "Toda a farinha de uma vez. Mexa 2 minutos")
    n0, nd, ne = Ln("flour", 0); s1, d1, e1 = Ln("flour", 1); s2 = Ln("flour", 2)[0]
    np_ = narr_progress("flour", t)
    pour = clamp((np_ - 0.05) / 0.25)
    poof = n0 + nd * 0.22
    stir = clamp((np_ - 0.35) / 0.6)
    props_on(ctx)
    flames(ctx, 500, 905, t, 0.6)
    saucepan(ctx, 500, 880, t, 1, hexc('fbe6b0') if pour < 0.6 else hexc('f4e6c4'), 0.3 * (1 - pour))
    if pour > 0.6: dough(ctx, 500, 712, 1.1, t, stir)
    if 0.3 < stir < 1: spoon(ctx, 500, 720, t)
    if 0 < pour < 1:
        flour_bag(ctx, 640, 560, -1.9 * math.sin(clamp(pour / 0.3) * math.pi / 2))
        if pour > 0.25: stream(ctx, 580, 560, 520, 700, (1, 1, 1), 44)
    ctx.restore()
    if 0 < pour and t < poof + 1: counter(ctx, 1, 0, "1½ XÍCARA DE FARINHA", (t - n0) * 2)
    elif stir > 0 and t < s1: counter(ctx, 1, 0, "MEXE, MEXE, MEXE!", (t - n0 - nd * 0.35) * 2)
    flour_cloud(ctx, t, poof, 500, 900, 2.0)
    white = clamp((t - poof - 0.2) / 0.4) * (1 - clamp((t - s2 - 1.5) / 0.6))
    draw_ovinho(ctx, HOST_O, FLOOR, t, 'shock' if t > poof + 0.2 and t < s2 + 1 else 'happy', talk=speaking("flour", t, "ovinho"),
                sugar=white, shake=1 if s1 < t < e1 else 0, jump=abs(math.sin(t * 9)) * 30 if s1 < t < e1 else 0)
    if white > 0.05:   # Ovinho todo branco de farinha
        ctx.save(); ctx.set_source_rgba(1, 1, 1, 0.55 * white); ellipse(ctx, HOST_O, FLOOR - 170, 120, 165); ctx.fill(); ctx.restore()
    draw_canela(ctx, HOST_C, FLOOR, t, 'laugh' if t > s2 else 'diva', talk=speaking("flour", t, "canela"),
                pose='point' if t > s2 else 'hip')
    draw_dialogue(ctx, "flour", t)

def s_eggs(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 3", "Massa morna + 4 ovos, um por um")
    n0, nd, ne = Ln("eggs", 0); s1, d1, e1 = Ln("eggs", 1); s2, d2, e2 = Ln("eggs", 2); s3, d3, e3 = Ln("eggs", 3)
    np_ = narr_progress("eggs", t)
    # os 4 ovos racham durante a narração e a fala do Ovinho (contagem)
    ta, tb = n0 + nd * 0.35, s1 + d1 * 0.75
    cracks = [clamp((t - (ta + k * (tb - ta) / 4)) / ((tb - ta) / 4 * 0.9)) for k in range(4)]
    props_on(ctx)
    bowl_lvl(ctx, 540, 840, hexc('f7d98f'), 0.85)
    dough(ctx, 540, 790, 0.85, t, 0.5 + 0.5 * sum(cracks) / 4)
    if t > ta: spoon(ctx, 540, 800, t, 12)
    for k in range(4):
        if cracks[k] >= 1: continue
        if cracks[k] == 0: ex, ey = 640 + k * 100, 690 + abs(math.sin(t * 8 + k)) * -10
        else: ex, ey = hop(clamp(cracks[k] * 2.2), (640 + k * 100, 690), (540, 680), 200)
        tiny_egg(ctx, ex, ey, t, 0.55, crack=clamp(cracks[k] * 1.5 - 0.4), seed=k)
    ctx.restore()
    nc = sum(1 for c in cracks if c > 0.45)
    if nc and t < s2: counter(ctx, nc, 4, "OVOS", (t - ta) * 2)
    # Ovinho explode de drama na contagem, depois desmaia
    expl = s1 < t < e1
    faint = e3 + 0.05
    f = ease_in_out((t - faint) / 0.4) if t > faint else 0
    if t < faint:
        draw_ovinho(ctx, HOST_O, FLOOR, t, 'shock' if expl else ('scared' if t > n0 + 1 else 'happy'),
                    talk=speaking("eggs", t, "ovinho"), shake=1 if expl else 0, sweat=t > n0 + 1,
                    jump=abs(math.sin(t * 10)) * 70 if expl else 0)
        if expl:
            q = back_out(clamp((t - s1) / 0.3))
            ctx.save(); ctx.translate(560, 1300); ctx.scale(q, q); ctx.rotate(-0.12)
            text_c(ctx, "NÃÃÃO!", 0, 0, 96, RED, outline=(1, 1, 1), ow=18); ctx.restore()
    else:
        draw_ovinho(ctx, HOST_O + 30 * f, FLOOR, t, 'dizzy', rot=1.5 * f, crack=0.15 + 0.85 * clamp((t - faint - 0.3) / 0.25), hat=0.35 * f,
                    jump=abs(math.sin((t - faint) * 9)) * 30 * max(0, 1 - (t - faint) / 0.8) if t > faint + 0.4 else 0)
    draw_canela(ctx, HOST_C, FLOOR, t, 'shout' if speaking("eggs", t, "canela") else ('smug' if t > e2 else 'diva'),
                talk=speaking("eggs", t, "canela"), pose='point' if s2 < t < e2 else 'hip')
    draw_dialogue(ctx, "eggs", t)

def s_fry(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 4", "Saco de confeitar (bico estrela) e óleo quente")
    n0, nd, ne = Ln("fry", 0); s1, d1, e1 = Ln("fry", 1); s2 = Ln("fry", 2)[0]
    np_ = narr_progress("fry", t)
    bag_in = clamp((np_ - 0.02) / 0.15)
    oil = clamp((np_ - 0.25) / 0.15)
    pipes = [clamp((np_ - (0.45 + k * 0.17)) / 0.15) for k in range(3)]
    props_on(ctx)
    flames(ctx, 500, 905, t, oil)
    saucepan(ctx, 500, 880, t, oil, hexc('e8c24a'), 0.6 * oil, w=260)
    # churros fritando (nado sincronizado depois da narração)
    for k in range(3):
        if pipes[k] < 1: continue
        fr = clamp((t - (n0 + nd * (0.6 + k * 0.17))) / 3.0)
        dance = t > s1 - 0.3
        yy = 708 - (abs(math.sin(t * 6 + k * 2)) * 60 if dance else 0)
        rot = (math.sin(t * 6 + k * 2) * 0.5 if dance else 0)
        churro(ctx, 400 + k * 100, yy, 200, 0.05 + rot, 0.2 + 0.7 * fr, 0, 'happy' if dance else 'shock', t, seed=k)
    if oil > 0.5:
        rnd = random.Random(int(t * 12))
        for _ in range(16):
            ctx.arc(500 + rnd.uniform(-220, 220), 712 + rnd.uniform(-20, 20), rnd.uniform(4, 9), 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 0.9, 0.7); ctx.set_line_width(3); ctx.stroke()
    # saco de confeitar espremendo e a tesoura cortando
    active = next((k for k in range(3) if 0 < pipes[k] < 1), None)
    if bag_in > 0 and t < s1:
        if active is not None:
            u = pipes[active]
            bx = 400 + active * 100
            piping_bag(ctx, bx, 690, u, t)
            ctx.save(); rrect(ctx, 0, 0, W, 712, 0); ctx.clip()
            churro(ctx, bx, 720 + 30 * u, 60 * u + 20, 1.57, 0.0)
            ctx.restore()
            scissors(ctx, bx + 170, 715, abs(math.sin(u * math.pi * 3)))
        elif oil < 1:
            x, y = hop(bag_in, (1150, 760), (800, 690), 160); piping_bag(ctx, x, y, 0, t)
            if 0 < oil < 1:
                bottle(ctx, 780, 620, -1.9 * math.sin(clamp(oil / 0.3) * math.pi / 2))
                if oil > 0.25: stream(ctx, 640, 610, 560, 760, hexc('f2c94c'), 14)
    ctx.restore()
    np = sum(1 for p in pipes if p >= 1)
    if np and t < s1: counter(ctx, np, 3, "CHURROS NA PANELA", (t - n0 - nd * 0.45) * 2)
    elif 0 < oil < 1: counter(ctx, 1, 0, "ÓLEO BEM QUENTE", (t - n0 - nd * 0.25) * 2)
    draw_ovinho(ctx, HOST_O, FLOOR, t, 'happy', talk=speaking("fry", t, "ovinho"), fan=t > n0 + 1 and t < s1, sweat=t > n0 + 1,
                jump=abs(math.sin(t * 6)) * 40 if t > s2 + 0.5 else 0, wave_arm=t > s2 + 0.5)
    draw_canela(ctx, HOST_C, FLOOR, t, 'laugh' if t > s2 else 'diva', talk=speaking("fry", t, "canela"),
                pose='point' if t > s2 else 'hip', jump=abs(math.sin(t * 6 + 1)) * 30 if t > s2 + 1 else 0)
    draw_dialogue(ctx, "fry", t)

def s_sugar(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 5", "Escorra e passe no açúcar com canela")
    n0, nd, ne = Ln("sugar", 0); s0, d0, e0 = Ln("sugar", 1); s1, d1, e1 = Ln("sugar", 2); s2 = Ln("sugar", 3)[0]
    np_ = narr_progress("sugar", t)
    roll = [clamp((t - (s0 + 0.5 + k * 0.5)) / 0.6) for k in range(3)]
    props_on(ctx)
    towel_plate(ctx, 300, 860)
    sugar_dish(ctx, 780, 860, clamp((np_ - 0.3) / 0.3))
    for i in range(3):
        r = roll[i]; x0, y0 = 240 + i * 60, 820 - i * 8
        if r <= 0:
            churro(ctx, x0, y0, 200, 0.1, 0.9, 0, 'happy', t, seed=i)
        else:
            xx = lerp(x0, 780 + (i - 1) * 60, ease_out(r)); yy = lerp(y0, 840, r) - math.sin(r * math.pi) * 140
            churro(ctx, xx, yy, 200, r * 6.28 + 0.1, 0.9, clamp(r * 1.3), 'happy', t, seed=i)
    ctx.restore()
    nr = sum(1 for r in roll if r > 0.6)
    if nr and t < s2: counter(ctx, nr, 3, "NO AÇÚCAR", (t - s0) * 2)
    spot = s0 - 0.2 < t < e0 + 0.3
    if spot:
        ctx.set_source_rgba(0, 0, 0, 0.35 * clamp((t - s0 + 0.2) / 0.3) * clamp((e0 + 0.3 - t) / 0.3)); ctx.paint()
    shaking = s0 < t < s1 + 0.2
    draw_canela(ctx, HOST_C, FLOOR, t, 'laugh' if shaking else ('diva' if t < ne else 'smug'),
                talk=speaking("sugar", t, "canela"), pose='shake' if shaking else 'hip', shake=1 if shaking else 0, spot=spot)
    if shaking or t < s1 + 1.2:
        powder(ctx, t, s0 + 0.2, s1 + 0.2, (HOST_C, FLOOR - 420), (780, 940), n=70, seed=4)
        powder(ctx, t, s0 + 0.6, s1 + 0.2, (HOST_C, FLOOR - 420), (HOST_O, FLOOR - 200), n=60, seed=9, spread=50)
    sneeze = s1
    hat = clamp((t - sneeze) / 0.7) if t > sneeze else 0
    hat = hat if hat < 1 else max(0, 1 - (t - sneeze - 0.7) / 0.5)
    recoil = math.exp(-(t - sneeze) * 6) * 50 if t > sneeze else 0
    m = 'sneeze' if sneeze - 0.1 < t < sneeze + 0.6 else ('happy' if t > sneeze or t < s0 else 'scared')
    draw_ovinho(ctx, HOST_O - recoil, FLOOR, t, m, talk=speaking("sugar", t, "ovinho"),
                sugar=clamp((t - s0 - 0.8) / 1.5), hat=hat * 0.9, rot=-0.3 * recoil / 50, wave_arm=t > sneeze + 0.6)
    draw_dialogue(ctx, "sugar", t)

def s_fill(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 6", "Recheie com doce de leite ou brigadeiro")
    n0, nd, ne = Ln("fill", 0); s1, d1, e1 = Ln("fill", 1); s2, d2, e2 = Ln("fill", 2); s3 = Ln("fill", 3)[0]
    np_ = narr_progress("fill", t)
    props_on(ctx)
    dulce_bowl(ctx, 300, 860)
    ctx.save(); ctx.translate(300, 820); text_c(ctx, "DOCE DE LEITE", 0, 110, 30, INK); ctx.restore()
    for i in range(3):
        fl = clamp((np_ - 0.2 - i * 0.2) / 0.2)
        x = 620 + i * 110
        churro(ctx, x, 830 - abs(math.sin(t * 5 + i)) * (20 if t > s3 else 0), 200, -1.35 + 0.1 * i, 0.9, 1, 'happy', t, seed=i)
        if fl > 0:   # recheio aparecendo na ponta
            ctx.arc(x + 10, 740, 20 * fl, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('a5652b')); ctx.fill()
    ctx.restore()
    if np_ > 0.2 and t < s1: counter(ctx, min(3, 1 + int((np_ - 0.2) / 0.2)), 3, "RECHEADOS", (t - n0) * 2)
    pop = back_out(clamp((t - (s1 - 0.5)) / 0.4)) if t > s1 - 0.5 else 0
    if pop > 0:
        joy = t > s3 - 0.1
        draw_lata(ctx, 560, FLOOR + 10, t, 1.0 * pop, 'joy' if joy else 'cry', talk=speaking("fill", t, "leite"),
                  jump=abs(math.sin(t * 8)) * 60 if joy else 0)
    hug = t > s2 - 0.2
    draw_ovinho(ctx, HOST_O + (90 * ease_out((t - s2 + 0.2) / 0.5) if hug else 0), FLOOR, t, 'happy' if t > s3 else 'scared',
                talk=speaking("fill", t, "ovinho"), wave_arm=hug, jump=abs(math.sin(t * 7)) * 40 if t > s3 else 0)
    draw_canela(ctx, HOST_C + 30, FLOOR, t, 'laugh' if t > s3 else 'diva', talk=False, pose='hip',
                jump=abs(math.sin(t * 6 + 1)) * 30 if t > s3 else 0)
    draw_dialogue(ctx, "fill", t)

def s_end(ctx, t, T):
    draw_bg(ctx, t)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 340); ctx.scale(p, p); ctx.rotate(-0.04)
    text_c(ctx, "RECEITA PRONTA!", 0, 0, 104, RED, outline=(1, 1, 1), ow=24)
    q = back_out(clamp((t - 0.5) / 0.5))
    ctx.scale(q, q); text_c(ctx, "Churros para sua festa", 0, 110, 66, GREEN, outline=(1, 1, 1), ow=18); ctx.restore()
    props_on(ctx)
    ellipse(ctx, 540, 880, 300, 60); fill_stroke(ctx, (1, 1, 1), 6)
    for i in range(7):
        q = back_out(clamp((t - 0.2 - i * 0.1) / 0.3))
        if q <= 0: continue
        ang = -0.9 + i * 0.3
        churro(ctx, 540 + (i - 3) * 60, 790 - (1 - q) * 300 - abs(math.sin(t * 7 + i)) * 8, 230, ang + 1.57 * 0 - 1.2 + i * 0.4,
               0.9, 1, 'happy', t, seed=40 + i)
    for i in range(8):
        a = 0.5 + 0.5 * math.sin(t * 6 + i * 1.3); ang = i / 8 * 2 * math.pi
        sparkle(ctx, 540 + 330 * math.cos(ang), 780 + 170 * math.sin(ang), 24 * a + 8, a)
    ctx.restore()
    draw_lata(ctx, 548, FLOOR + 10, t, 0.78, 'joy', jump=abs(math.sin(t * 6 + 2)) * 45)
    draw_ovinho(ctx, HOST_O - 20, FLOOR, t, 'happy', talk=speaking("end", t, "ovinho"), jump=abs(math.sin(t * 5)) * 50,
                sugar=1, wave_arm=True)
    cl = speaking("end", t, "canela")
    draw_canela(ctx, HOST_C + 20, FLOOR, t, 'laugh' if cl else 'diva', talk=cl, pose='kiss' if cl else 'hip',
                jump=abs(math.sin(t * 5 + 1)) * 30)
    draw_dialogue(ctx, "end", t)

SCENE_FUNCS = {"intro": s_intro, "ingr": s_ingr, "boil": s_boil, "flour": s_flour, "eggs": s_eggs,
               "fry": s_fry, "sugar": s_sugar, "fill": s_fill, "end": s_end}

def sfx_events(Ln, starts, T):
    ev = [dict(sfx="pop", t=max(0, starts[n] - 0.12), gain=0.5) for n in ORDER[1:]]
    ev.append(dict(sfx="sparkle", t=Ln("intro", 1)[0] - 0.5, gain=0.6))
    faint = Ln("intro", 4)[2] - 0.2
    ev += [dict(sfx="faint", t=faint + 0.4, gain=0.7, kind="peak"), dict(sfx="trip", t=faint + 0.42, gain=0.5, kind="peak")]
    n0, nd, _ = Ln("ingr", 0)
    ev += [dict(sfx="pop", t=n0 + nd * (i / 8 * 0.93), gain=0.35) for i in range(8)]
    n0, nd, _ = Ln("boil", 0)
    ev += [dict(sfx="plop", t=n0 + nd * (0.08 + k * 0.14 + 0.1), gain=0.5, kind="peak") for k in range(4)]
    ev.append(dict(sfx="sizzle", t=n0 + nd * 0.85, gain=0.25, kind="bed", dur=T["boil"] - nd * 0.85 - 0.6))
    n0, nd, _ = Ln("flour", 0)
    ev.append(dict(sfx="plop", t=n0 + nd * 0.22, gain=0.8, kind="peak"))
    ev.append(dict(sfx="trip", t=Ln("flour", 1)[0] - 0.1, gain=0.4))
    n0, nd, _ = Ln("eggs", 0); s1, d1, _ = Ln("eggs", 1)
    ta, tb = n0 + nd * 0.35, s1 + d1 * 0.75
    ev += [dict(sfx="crack", t=ta + k * (tb - ta) / 4 + (tb - ta) / 4 * 0.9 * 0.45, gain=0.7, kind="peak") for k in range(4)]
    faint = Ln("eggs", 3)[2] + 0.05
    ev += [dict(sfx="faint", t=faint + 0.4, gain=0.7, kind="peak"), dict(sfx="crack", t=faint + 0.42, gain=0.8, kind="peak")]
    n0, nd, _ = Ln("fry", 0)
    ev.append(dict(sfx="sizzle", t=starts["fry"] + 0.5 + nd * 0.3, gain=0.4, kind="bed", dur=T["fry"] - nd * 0.3 - 0.6))
    ev += [dict(sfx="chop", t=n0 + nd * (0.45 + k * 0.17 + 0.12), gain=0.4, maxlen=0.3) for k in range(3)]
    ev.append(dict(sfx="sparkle", t=Ln("sugar", 1)[0] - 0.2, gain=0.6))
    ev.append(dict(sfx="sparkle", t=Ln("fill", 3)[0], gain=0.5))
    ev.append(dict(sfx="sparkle", t=starts["end"] + 0.2, gain=0.5))
    return ev
