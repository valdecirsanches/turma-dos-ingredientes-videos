"""EPISÓDIO DE REFERÊNCIA: Rabanada para sua festa (formato prático).
Formato: cada PASSO começa com a narração da Dona Canela ('narr', legenda embaixo) enquanto os ingredientes
entram PULANDO no recipiente com contador (1/3, 2/3...); depois vêm as piadas; no fim, a receita pronta.
Executado dentro de engine.py (tem acesso a todos os helpers de desenho)."""

TITLE = "Rabanada para sua festa"
ORDER = ["intro", "ingr", "cut", "milk", "eggs", "fry", "sugar", "end"]
PAD = 0.6
# (quem, texto, pausa antes). 'narr' = narração (voz da Dona Canela, take separado: arquivos narr_0..n).
SCRIPT = {
    "intro": [("ovinho", "Hoje tem RABANADA!!", 0.8),
              ("canela", "Saiam da frente! A ESTRELA da rabanada chegou!", 1.5),
              ("ovinho", "Ué... a estrela não era a rabanada?", 0.3),
              ("canela", "Amor, eu sou a CANELA. Sem mim, é só pão molhado.", 0.3)],
    "ingr":  [("narr", "Você vai precisar de: 5 pães amanhecidos, 2 xícaras de leite, ½ lata de leite condensado, 3 ovos, óleo, açúcar e canela.", 0.6),
              ("leite", "Meia lata?! Ninguém me usa inteiro... só pela METADE!", 0.4),
              ("ovinho", "Calma! A outra metade a gente come de COLHER!", 0.3),
              ("leite", "Sério? Eu tô EMOCIONADO!", 0.3)],
    "cut":   [("narr", "Anota aí, querido! Corte os pães em fatias grossas, de dois dedos.", 0.5),
              ("pao", "Hã? Que faca é essa?! Eu tenho idade pra ser seu AVÔ!", 0.6),
              ("ovinho", "Ai, não consigo olhar! Não consigo!", 0.3),
              ("pao", "Pronto. Agora eu sou pão FATIADO. Tô moderno!", 0.5)],
    "milk":  [("narr", "Numa tigela, coloque 2 xícaras de leite e ½ lata de leite condensado. Misture bem e molhe as fatias dos dois lados.", 0.5),
              ("leite", "Leva meu leite... leva meu coração!", 0.2),
              ("pao", "Aaah... spa de leite. Me chama de BRIOCHE.", 2.6),
              ("canela", "Brioche? Você é pão de ONTEM, meu bem.", 0.3)],
    "eggs":  [("narr", "Em outro prato, quebre 3 ovos e bata bem. Depois, passe cada fatia no ovo.", 0.5),
              ("ovinho", "OVOS BATIDOS?! QUEM FEZ ISSO?!", 0.3),
              ("canela", "Pronto. Ficou CHOCADO.", 1.1),
              ("ovinho", "Eu vi a luz... era a geladeira.", 1.2)],
    "fry":   [("narr", "Frite em óleo quente, fogo médio, até dourar dos dois lados.", 0.5),
              ("pao", "Me vira! ME VIRA! Esse lado já tá BRONZEADO!", 0.4),
              ("ovinho", "Tá calor aqui ou é medo de virar ovo frito?", 1.0),
              ("canela", "Sai daí, Ovinho! Ovo perto de frigideira é filme de TERROR!", 0.2)],
    "sugar": [("narr", "Escorra no papel toalha e passe no açúcar com canela. A parte mais importante... EU.", 0.5),
              ("canela", "Agora... o MEU momento! Brilha, canela!", 0.3),
              ("ovinho", "ATCHIM! Virei ovo de Páscoa!", 1.0),
              ("canela", "Errou o feriado, querido.", 0.3)],
    "end":   [("pao", "Eu era pão velho... agora sou SOBREMESA!", 1.0),
              ("ovinho", "Segue o canal, que sempre temos receitas novas!", 0.2),
              ("canela", "E dá like na estrela aqui, tá?", 0.2)],
}

GUEST_BUB = {"ingr": ((540, 1170), (540, 1340)), "cut": ((540, 575), (560, 720)),
             "milk": {"leite": ((640, 575), (800, 720)), "pao": ((470, 590), (540, 840))},
             "fry": ((470, 590), (440, 840)), "end": ((540, 600), (540, 700))}

def s_intro(ctx, t, T):
    draw_bg(ctx, t)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 330); ctx.scale(p, p); ctx.rotate(-0.04)
    text_c(ctx, "RABANADA", 0, 0, 150, RED, outline=(1, 1, 1), ow=26)
    text_c(ctx, "PARA SUA FESTA", 0, 140, 96, GREEN, outline=(1, 1, 1), ow=22)
    ctx.restore()
    for i, (sx, sy) in enumerate([(150, 260), (930, 300), (180, 600), (900, 610)]):
        a = 0.5 + 0.5 * math.sin(t * 5 + i * 2); sparkle(ctx, sx, sy, 30 * a + 10, a)
    s0, d0, e0 = Ln("intro", 0); s1, d1, e1 = Ln("intro", 1); s3 = Ln("intro", 3)[0]
    trip = e0 + 0.05
    # Ovinho runs in, jumps excited, trips and faceplants
    ein = ease_out(t / 0.7)
    fall = ease_in_out((t - trip) / 0.35) if t > trip else 0
    getup = ease_in_out((t - s3 - 0.4) / 0.6) if t > s3 + 0.4 else 0
    rot = 1.45 * fall * (1 - getup)
    jump = abs(math.sin(t * 7)) * 50 if (0.6 < t < trip) else 0
    xo = lerp(-220, HOST_O, ein) + 60 * fall * (1 - getup)
    mood = 'happy' if t < trip else ('closed' if getup < 0.5 else 'shock')
    draw_ovinho(ctx, xo, FLOOR, t, mood, talk=speaking("intro", t, "ovinho"), rot=rot, jump=jump,
                wave_arm=t < trip, hat=clamp((t - trip) / 0.6) * (1 - getup) * 0.5)
    # Dona Canela: spinning diva entrance with sparkles
    cin = trip + 0.45
    ce = ease_out((t - cin) / 0.6) if t > cin else 0
    if t > cin - 0.05:
        spin = clamp(1 - (t - cin) / 0.7) if t < cin + 0.7 else 0
        for k in range(8):
            a = t * 3 + k * 0.8
            sparkle(ctx, HOST_C + 150 * math.cos(a), FLOOR - 220 + 160 * math.sin(a), 18, 0.8 * spin + 0.2 * (t < s1 + 1))
        draw_canela(ctx, lerp(W + 200, HOST_C, ce), FLOOR, t, 'smug' if t > s1 + d1 else 'diva',
                    talk=speaking("intro", t, "canela"), pose='hip', spin=spin)
    draw_dialogue(ctx, "intro", t)


# ---------------------------------------------------------------- utensílios práticos deste episódio
def bowl_lvl(ctx, x, y, liquid, level, w=240, empty=None):
    """tigela cujo conteúdo vai de vazio (level 0) até cheio (1)"""
    empty = empty or hexc('dfe7f0'); col = mix(empty, liquid, clamp(level * 1.6))
    bowl(ctx, x, y, col, w)
    if 0 < level < 1:
        ctx.set_source_rgba(1, 1, 1, 0.35); ellipse(ctx, x + 40, y - 6, w * 0.3 * level, 6); ctx.fill()

def cup(ctx, x, y, tilt, num, fill=None, s=1.0):
    fill = fill or hexc('fffaf0')
    """xícara medidora com número; tilt em radianos (negativo = derrama para a esquerda)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    ctx.move_to(-50, -60); ctx.line_to(50, -60); ctx.line_to(40, 50); ctx.line_to(-40, 50); ctx.close_path()
    fill_stroke(ctx, hexc('e8f2ff'), 6)
    ctx.move_to(-44, -30); ctx.line_to(44, -30); ctx.line_to(40, 46); ctx.line_to(-40, 46); ctx.close_path()
    ctx.set_source_rgba(*fill, 0.95); ctx.fill()
    ctx.new_path(); ctx.arc(62, -5, 26, -1.3, 1.3); ctx.set_line_width(10); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.restore()
    ctx.save(); ctx.translate(x, y + 90)
    q = 1
    ctx.arc(0, 0, 34, 0, 2 * math.pi); fill_stroke(ctx, GOLD, 5)
    text_c(ctx, str(num), 0, 16, 46); ctx.restore()

def stream(ctx, x0, y0, x1, y1, col, w=20, a=1.0):
    ctx.set_source_rgba(*col, a); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0); ctx.curve_to(x0 - 20, y0 + 30, x1, (y0 + y1) / 2, x1, y1); ctx.stroke()

def whisk(ctx, x, y, t, speed=14):
    a = math.sin(t * speed) * 0.5
    ctx.save(); ctx.translate(x + 50 * math.sin(t * speed), y); ctx.rotate(a * 0.4 + 0.3)
    rrect(ctx, -10, -230, 20, 90, 10); fill_stroke(ctx, hexc('b5763f'), 5)
    ctx.set_line_width(5); ctx.set_source_rgb(*hexc('9aa3ae'))
    for k in (-24, -8, 8, 24):
        ctx.move_to(0, -140); ctx.curve_to(k * 1.6, -100, k * 1.6, -10, 0, 0); ctx.stroke()
    ctx.restore()

def tiny_egg(ctx, x, y, t, s=0.55, crack=0.0, seed=0):
    """ovo comum (parente distante do Ovinho), com carinha apavorada; crack>0 abre a casca"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if crack <= 0:
        ctx.translate(math.sin(t * 50 + seed) * 3, 0)
        ellipse(ctx, 0, 0, 70, 90); fill_stroke(ctx, hexc('fdf3e1'), 8)
        for sd in (-1, 1):
            ellipse(ctx, sd * 24, -12, 14, 18); fill_stroke(ctx, (1, 1, 1), 5)
            ctx.arc(sd * 24, -10, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ellipse(ctx, 0, 30, 12, 16); ctx.set_source_rgb(*hexc('7a2a20')); ctx.fill()
    else:
        sp = 40 + 60 * crack
        for sd in (-1, 1):
            ctx.save(); ctx.translate(sd * sp, -20 * crack); ctx.rotate(sd * 0.9 * crack)
            ctx.new_path(); ctx.arc(0, 0, 70, 0.0 if sd < 0 else math.pi * 0.5, math.pi * 0.5 if sd < 0 else math.pi)
            ctx.arc_negative(0, 0, 0.1, 0, 0)
            ctx.new_path(); ellipse(ctx, 0, 0, 60, 72)
            ctx.set_source_rgb(*hexc('fdf3e1')); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgb(*INK); ctx.stroke()
            ctx.restore()
        ellipse(ctx, 0, 40 + 120 * crack, 32, 26); fill_stroke(ctx, hexc('ffc21a'), 5)
    ctx.restore()

def bottle(ctx, x, y, tilt, col=None, label="ÓLEO"):
    col = col or hexc('f2c94c')
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    rrect(ctx, -45, -110, 90, 200, 24); fill_stroke(ctx, mix(col, (1, 1, 1), 0.2), 6)
    rrect(ctx, -18, -160, 36, 56, 8); fill_stroke(ctx, mix(col, (1, 1, 1), 0.2), 6)
    rrect(ctx, -22, -178, 44, 24, 6); fill_stroke(ctx, RED, 5)
    rrect(ctx, -40, -40, 80, 70, 10); fill_stroke(ctx, (1, 1, 1), 4)
    text_c(ctx, label, 0, 4, 24, INK); ctx.restore()

def flames(ctx, x, y, t, on):
    if on <= 0: return
    for k in range(7):
        fx = x - 210 + k * 70; h = (40 + 14 * math.sin(t * 18 + k * 1.7)) * on
        ctx.move_to(fx - 16, y); ctx.curve_to(fx - 14, y - h * 0.6, fx - 4, y - h * 0.8, fx, y - h)
        ctx.curve_to(fx + 4, y - h * 0.8, fx + 14, y - h * 0.6, fx + 16, y); ctx.close_path()
        ctx.set_source_rgba(*hexc('3d8bff'), 0.9); ctx.fill()

def towel_plate(ctx, x, y):
    ellipse(ctx, x, y, 200, 46); fill_stroke(ctx, (1, 1, 1), 6)
    ctx.save(); ctx.translate(x, y - 6); ctx.rotate(0.06)
    rrect(ctx, -140, -34, 280, 64, 8); ctx.set_source_rgb(*hexc('f6f6ee')); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(2); ctx.stroke()
    ctx.set_source_rgba(*INK, 0.12)
    for k in range(-3, 4): ctx.arc(k * 38, 0, 10, 0, 2 * math.pi); ctx.stroke()
    ctx.restore()

def sugar_dish(ctx, x, y, level):
    ellipse(ctx, x, y + 12, 190, 52); fill_stroke(ctx, hexc('e44c4c'), 6)
    ellipse(ctx, x, y, 170, 40); ctx.set_source_rgb(*hexc('fbe9e9')); ctx.fill()
    if level > 0:
        rnd = random.Random(11)
        ellipse(ctx, x, y + 2, 150 * level, 30 * level); ctx.set_source_rgb(*mix(hexc('fffdf8'), hexc('d9a066'), 0.25)); ctx.fill()
        for i in range(int(80 * level)):
            ctx.set_source_rgb(*(hexc('8a4a1b') if i % 3 == 0 else hexc('ffffff')))
            ctx.arc(x + rnd.uniform(-130, 130) * level, y + rnd.uniform(-22, 24) * level, 3, 0, 2 * math.pi); ctx.fill()

def ingr_icon(ctx, i, x, y, s, t):
    """ícones dos ingredientes que aparecem no balcão enquanto a narração lista"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if i == 0: bread_roll(ctx, 0, 0, 0.55)
    elif i == 1: cup(ctx, 0, -10, 0, 2, s=0.7)
    elif i == 2: draw_lata(ctx, 0, 60, t, 0.5, 'cry')
    elif i == 3:
        for k in (-1, 0, 1): tiny_egg(ctx, k * 46, 10, t, 0.4, seed=k)
    elif i == 4: bottle(ctx, 0, 40, 0)
    elif i == 5: sugar_dish(ctx, 0, 30, 1);
    ctx.restore()

def counter(ctx, n, total, label, p, x=540, y=548):
    """contador grande que pula a cada ingrediente que entra: '2 / 3 OVOS'"""
    if p <= 0 or n <= 0: return
    q = back_out(clamp(p / 0.25))
    ctx.save(); ctx.translate(x, y); ctx.scale(q, q); ctx.rotate(-0.05)
    txt = f"{n}/{total} {label}" if total else label
    font(ctx, 64); w = ctx.text_extents(txt).x_advance + 70
    rrect(ctx, -w / 2, -58, w, 84, 42); fill_stroke(ctx, GOLD, 6)
    text_c(ctx, txt, 0, 6, 64, INK)
    ctx.restore()

def hop(p, a, b, h=220):
    """posição de um pulo em arco de a até b (p 0..1)"""
    e = ease_in_out(p)
    return lerp(a[0], b[0], e), lerp(a[1], b[1], e) - math.sin(p * math.pi) * h

# ================================================================ cenas
INGR = ["5 pães franceses amanhecidos", "2 xícaras de leite", "½ lata de leite condensado",
        "3 ovos", "Óleo para fritar", "Açúcar e canela"]

def s_ingr(ctx, t, T):
    draw_bg(ctx, t)
    p = ease_out(t / 0.45)
    np_ = narr_progress("ingr", t)
    ctx.save(); ctx.translate(0, (1 - p) * -900)
    rrect(ctx, 70, 160, W - 140, 840, 40); fill_stroke(ctx, (1, 1, 1), 7)
    font(ctx, 40); pw = ctx.text_extents("INGREDIENTES").x_advance + 70
    rrect(ctx, W / 2 - pw / 2, 130, pw, 70, 35); fill_stroke(ctx, RED, 6)
    text_c(ctx, "INGREDIENTES", W / 2, 180, 40, (1, 1, 1))
    s1 = Ln("ingr", 1)[0]
    for i, item in enumerate(INGR):
        ti = i / 6 * 0.92                     # each item appears when the narrator says it
        q = back_out(clamp((np_ - ti) / 0.06)) if t > Ln("ingr", 0)[0] else 0
        if q <= 0: continue
        y = 300 + i * 118
        cur = ti <= np_ < ti + 1 / 6 * 0.92
        if (i == 2 and t > s1 - 0.3) or cur:
            ctx.set_source_rgba(*hexc('ffd84d'), 0.6); rrect(ctx, 110, y - 58, W - 220, 80, 20); ctx.fill()
        ctx.save(); ctx.translate(140, y - 16); ctx.scale(q, q)
        ctx.new_path(); ctx.arc(0, 0, 26, 0, 2 * math.pi); fill_stroke(ctx, GOLD, 5)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.move_to(-12, 0); ctx.line_to(-3, 10); ctx.line_to(14, -10); ctx.stroke()
        ctx.restore()
        font(ctx, 46); ctx.set_source_rgba(*INK, clamp(q)); ctx.move_to(190, y); ctx.show_text(item)
    ctx.restore()
    s2 = Ln("ingr", 2)[0]; s3 = Ln("ingr", 3)[0]
    pop = back_out(clamp((t - (s1 - 0.5)) / 0.4)) if t > s1 - 0.5 else 0
    if pop > 0:
        joy = t > s3 - 0.1
        draw_lata(ctx, 545, FLOOR + 10, t, 1.05 * pop, 'joy' if joy else 'cry', talk=speaking("ingr", t, "leite"),
                  jump=abs(math.sin(t * 8)) * 60 if joy else 0)
    draw_ovinho(ctx, HOST_O - 20, FLOOR, t, 'happy', talk=speaking("ingr", t, "ovinho"), wave_arm=speaking("ingr", t, "ovinho"))
    draw_canela(ctx, HOST_C + 30, FLOOR, t, 'diva' if t < s1 else 'smug', talk=speaking("ingr", t, "canela"), pose='hip')
    draw_dialogue(ctx, "ingr", t)

def s_cut(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 1", "Corte os pães em fatias grossas (2 dedos)")
    s0, d0, e0 = Ln("cut", 1); s1, d1, e1 = Ln("cut", 2); s2, d2, e2 = Ln("cut", 3)
    props_on(ctx)
    rrect(ctx, 170, 760, 740, 70, 30); fill_stroke(ctx, hexc('d9a066'), 6)
    c0, c1 = s1, s2 - 0.1
    cuts = int(clamp((t - c0) / (c1 - c0)) * 4.999) if t > c0 else 0
    if cuts == 0:
        mood = 'sleep' if t < s0 - 0.2 else ('shock' if t < e0 else 'grumpy')
        draw_pao(ctx, 560, 690, t, 0.95, mood, talk=speaking("cut", t, "pao"))
        ky = lerp(-260, 450, ease_out((t - (s0 - 0.6)) / 0.5)) + 12 * math.sin(t * 3)
        knife(ctx, 780, ky, 0.3)
    else:
        done = t > c1
        for i in range(cuts):
            pop_ = back_out(clamp((t - (c0 + i * (c1 - c0) / 5)) / 0.25))
            xx = 280 + i * 125 if done else 260 + i * 80
            slice_face(ctx, xx, 700 - 30 * pop_ * (1 - done) - (abs(math.sin(t * 6 + i)) * 20 if done else 0), 0.95,
                       rot=-0.1 + 0.1 * math.sin(t * 4 + i), seed=i, t=t, mood='proud' if done else 'shock',
                       talk=speaking("cut", t, "pao"), shades=clamp((t - s2) / 0.4) if t > s2 else 0)
        if not done:
            draw_pao(ctx, 620 + cuts * 40, 690, t, 0.95 * (1 - cuts * 0.15), 'shock', talk=False)
            ph = ((t - c0) / ((c1 - c0) / 5)) % 1
            knife(ctx, 470 + cuts * 75, 480 + 130 * math.sin(ph * math.pi), 0.0)
    ctx.restore()
    if cuts and t < e2: counter(ctx, cuts, 5, "FATIAS", (t - c0) * 2)
    draw_ovinho(ctx, HOST_O, FLOOR, t, 'scared' if t > s0 else 'happy', talk=speaking("cut", t, "ovinho"),
                cover_eyes=t > s0, sweat=t > s0)
    draw_canela(ctx, HOST_C, FLOOR, t, 'diva' if t < s0 else 'smug', talk=speaking("cut", t, "canela"), pose='point' if t < e0 - d0 else 'hip')
    draw_dialogue(ctx, "cut", t)

def s_milk(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 2", "Leite + ½ lata de leite condensado. Molhe as fatias")
    n0, nd, ne = Ln("milk", 0); l0, ld, le = Ln("milk", 1); p0, pd, pe = Ln("milk", 2); c0 = Ln("milk", 3)[0]
    np_ = narr_progress("milk", t)
    # timeline: cup 1 (0-.28), cup 2 (.3-.55), can pours (.6 .. end of leite line), whisk, slice dips both sides
    cup1 = clamp((np_ - 0.02) / 0.26); cup2 = clamp((np_ - 0.3) / 0.25)
    can_a, can_b = n0 + nd * 0.6, le + 0.1
    mix_a, mix_b = le + 0.1, le + 1.0
    dip_a = mix_b + 0.05; dip_b = p0 - 0.05
    level = 0.33 * cup1 + 0.33 * cup2 + 0.34 * clamp((t - can_a) / (can_b - can_a))
    liquid = mix(hexc('fffaf0'), hexc('f3e2bf'), clamp((t - can_a) / (can_b - can_a)))
    props_on(ctx)
    bowl_lvl(ctx, 500, 840, liquid, level)
    if t > mix_a and t < mix_b: whisk(ctx, 500, 830, t)
    # slice: waits, hops in, flips (both sides), then relaxes in the "spa"
    if t < dip_a:
        slice_face(ctx, 200, 700 + 6 * math.sin(t * 3), 0.85, seed=3, t=t, mood='happy')
    elif t < dip_b:
        u = (t - dip_a) / (dip_b - dip_a)
        hp = clamp(u / 0.35)
        xx = lerp(200, 500, hp); yy = 700 - math.sin(hp * math.pi) * 150 + hp * 100
        flip = math.sin(clamp((u - 0.45) / 0.4) * math.pi) * 3.1
        slice_face(ctx, xx, yy - (60 * math.sin(clamp((u - 0.45) / 0.4) * math.pi)), 0.9, rot=flip,
                   wet=clamp(u), seed=3, t=t, mood='shock' if 0.4 < u < 0.9 else 'happy')
    else:
        ctx.save(); rrect(ctx, 0, 0, W, 836, 0); ctx.clip()
        slice_face(ctx, 500, 800 + 6 * math.sin(t * 2), 1.05, rot=-0.25, wet=1, seed=3, t=t,
                   mood='proud', talk=speaking("milk", t, "pao"), cucumber=t > dip_b + 0.3)
        ctx.restore()
    if dip_a + 0.3 < t < dip_a + 0.8:
        k = clamp((t - dip_a - 0.3) / 0.5)
        for i in range(7):
            a = math.pi + i / 6 * math.pi
            ctx.set_source_rgba(1, 1, 1, 1 - k); ctx.arc(500 + math.cos(a) * 160 * k, 830 + math.sin(a) * 140 * k, 12, 0, 2 * math.pi); ctx.fill()
    ctx.restore()
    # measuring cups pouring (screen space)
    for k, (cp, num) in enumerate(((cup1, 1), (cup2, 2))):
        if 0 < cp < 1:
            if cp < 0.3:   # cup jumps in
                cx, cy = hop(cp / 0.3, (1150, 900), (690, 760), 260); tilt = -0.3 * math.sin(cp / 0.3 * math.pi)
            else:
                cx, cy = 690, 760; u = (cp - 0.3) / 0.7
                tilt = -1.6 * math.sin(clamp(u / 0.7) * math.pi / 2) if u < 0.8 else -1.6 * (1 - (u - 0.8) / 0.2)
            cup(ctx, cx, cy, tilt, num)
            if 0.45 < cp < 0.9: stream(ctx, 625, 770, 560, 930, hexc('fffaf0'), 22)
    if cup1 > 0.3 and t < can_a: counter(ctx, 2 if cup2 > 0.3 else 1, 2, "XÍCARAS DE LEITE", (t - n0) * 2)
    elif can_a <= t < mix_b: counter(ctx, 1, 0, "½ LATA DE CONDENSADO", (t - can_a) * 2)
    # condensed milk can pours, crying
    if t > can_a - 0.4:
        ina = ease_out((t - can_a + 0.4) / 0.4)
        pouring = can_a < t < can_b
        tilt = -0.95 * (ease_out((t - can_a) / 0.4) if t < can_b else 1 - clamp((t - can_b) / 0.5))
        if pouring and t > can_a + 0.3: stream(ctx, 728, 790, 590, 930, hexc('f3dcae'), 20)
        lx, ly = hop(ina, (1250, 1000), (880, 900), 200)
        draw_lata(ctx, lx, ly, t, 0.75, 'cry', talk=speaking("milk", t, "leite"), tilt=tilt)
    draw_ovinho(ctx, HOST_O, FLOOR, t, 'happy', talk=False)
    draw_canela(ctx, HOST_C, FLOOR, t, 'diva' if t < ne else 'smug', talk=speaking("milk", t, "canela"),
                pose='point' if t > c0 else 'hip')
    draw_dialogue(ctx, "milk", t)

def s_eggs(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 3", "Bata 3 ovos e passe cada fatia no ovo")
    n0, nd, ne = Ln("eggs", 0); s0, d0, e0 = Ln("eggs", 1); s1, d1, e1 = Ln("eggs", 2); s2 = Ln("eggs", 3)[0]
    np_ = narr_progress("eggs", t)
    cracks = [clamp((np_ - (0.05 + k * 0.17)) / 0.12) for k in range(3)]
    beat = n0 + nd * 0.6 < t < e0 + 0.2
    level = sum(cracks) / 3
    faint = e0 + 0.05
    dip_a, dip_b = s1 - 0.2, s1 + 1.4
    props_on(ctx)
    bowl_lvl(ctx, 540, 830, hexc('ffcf3d') if t > n0 + nd * 0.6 else hexc('ffe28a'), level)
    if beat:
        ctx.set_source_rgba(*hexc('f2a922'), 0.9); ctx.set_line_width(6)
        for k in range(3):
            a = t * 9 + k * 2.1
            ellipse(ctx, 540 + 60 * math.cos(a), 830 + 10 * math.sin(a), 70, 14); ctx.stroke()
        whisk(ctx, 540, 820, t, 20)
    for k in range(3):   # three regular eggs line up and crack into the bowl
        if cracks[k] >= 1: continue
        if cracks[k] == 0: ex, ey = 700 + k * 110, 700 + abs(math.sin(t * 8 + k)) * -10
        else: ex, ey = hop(clamp(cracks[k] * 2.2), (700 + k * 110, 700), (540, 690), 200)
        tiny_egg(ctx, ex, ey, t, 0.6, crack=clamp(cracks[k] * 1.5 - 0.4), seed=k)
    if dip_a < t < dip_b:   # one slice gets dunked in the egg
        u = (t - dip_a) / (dip_b - dip_a)
        yy = 650 + 170 * math.sin(u * math.pi)
        ctx.save(); rrect(ctx, 0, 0, W, 826 if 0.25 < u < 0.75 else H, 0); ctx.clip()
        slice_face(ctx, 540, yy, 0.95, wet=1, seed=5, t=t, mood='shock'); ctx.restore()
    elif t > dip_b:
        slice_face(ctx, 820, 700, 0.85, wet=1, seed=5, t=t, mood='happy')
        ctx.set_source_rgba(*hexc('ffcf3d'), 0.9); ellipse(ctx, 820, 700, 52, 42); ctx.fill()
        slice_face(ctx, 820, 700, 0.85, wet=1, seed=5, t=t, mood='happy')
    ctx.restore()
    nc = sum(1 for c in cracks if c > 0.45)
    if nc and t < s0 - 0.1: counter(ctx, nc, 3, "OVOS", (t - n0) * 2)
    if s0 - 0.1 < t < faint:
        q = back_out(clamp((t - s0 + 0.1) / 0.3))
        ctx.save(); ctx.translate(300, 1000); ctx.scale(q, q); ctx.rotate(-0.15)
        text_c(ctx, "!!!", 0, 0, 120, RED, outline=(1, 1, 1), ow=18); ctx.restore()
    f = ease_in_out((t - faint) / 0.4) if t > faint else 0
    bounce = abs(math.sin((t - faint) * 9)) * 30 * max(0, 1 - (t - faint) / 0.8) if t > faint + 0.4 else 0
    if t < faint:
        worried = t > n0 + 0.4
        draw_ovinho(ctx, HOST_O, FLOOR, t, 'shock' if t > s0 - 0.2 else ('scared' if worried else 'happy'),
                    talk=speaking("eggs", t, "ovinho"), sweat=worried, shake=1 if t > s0 else 0)
    else:
        draw_ovinho(ctx, HOST_O + 30 * f, FLOOR, t, 'dizzy', talk=speaking("eggs", t, "ovinho"), rot=1.5 * f,
                    jump=bounce, crack=0.15 + 0.85 * clamp((t - faint - 0.3) / 0.25), hat=0.35 * f)
    draw_canela(ctx, HOST_C, FLOOR, t, 'diva' if t < ne else 'smug', talk=speaking("eggs", t, "canela"),
                pose='point' if s1 < t < s2 else 'hip')
    draw_dialogue(ctx, "eggs", t)

def s_fry(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 4", "Frite em óleo quente, fogo médio, dos dois lados")
    n0, nd, ne = Ln("fry", 0); s0, d0, e0 = Ln("fry", 1); s1, d1, e1 = Ln("fry", 2); s2, d2, e2 = Ln("fry", 3)
    np_ = narr_progress("fry", t)
    oil = clamp((np_ - 0.02) / 0.3); fire = clamp((np_ - 0.3) / 0.15)
    drops = [clamp((np_ - (0.5 + k * 0.14)) / 0.12) for k in range(3)]
    flip0 = e0 + 0.1
    props_on(ctx)
    flames(ctx, 440, 890, t, fire)
    # pan: empty -> oil
    rrect(ctx, 440 + 250, 820 - 22, 300, 44, 22); fill_stroke(ctx, hexc('2f2f36'), 6)
    ellipse(ctx, 440, 834, 290, 74); fill_stroke(ctx, hexc('2f2f36'), 6)
    ellipse(ctx, 440, 820, 260, 58); ctx.set_source_rgb(*mix(hexc('4a4a55'), hexc('d8b13c'), oil)); ctx.fill()
    if oil > 0.5:
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(4)
        for i in range(3): ellipse(ctx, 380 + i * 70 + 20 * math.sin(t * 3 + i), 812, 40, 8); ctx.stroke()
    for i, (dx, dy) in enumerate([(-130, -6), (0, 8), (130, -4)]):
        if drops[i] <= 0:
            slice_face(ctx, 160 + i * 20, 640 - i * 10, 0.7, seed=10 + i, t=t, mood='happy', wet=1)
            continue
        d = ease_out(drops[i])
        fl = 0
        if flip0 + i * 0.12 < t < flip0 + i * 0.12 + 0.6:
            fl = math.sin((t - flip0 - i * 0.12) / 0.6 * math.pi)
        flipped = t > flip0 + i * 0.12 + 0.3
        fr = clamp((t - (n0 + nd * (0.5 + i * 0.14))) / 4.0)
        xx = lerp(160 + i * 20, 440 + dx, d); yy = lerp(640, 826 + dy, d) - math.sin(d * math.pi) * 120
        slice_face(ctx, xx, yy - fl * 170, 0.95, rot=fl * 3.1 + 0.05 * math.sin(t * 20 + i),
                   fried=fr * (0.8 + 0.05 * i), seed=10 + i, t=t, mood='shock' if not flipped else 'proud',
                   talk=(i == 1 and speaking("fry", t, "pao")), sweat=not flipped,
                   shades=clamp((t - flip0 - 0.6 - i * 0.1) / 0.3) if flipped else 0)
    if oil > 0.5:
        rnd = random.Random(int(t * 12))
        for _ in range(14):
            bx = 440 + rnd.uniform(-230, 230); by = 815 + rnd.uniform(-40, 40)
            ctx.arc(bx, by, rnd.uniform(4, 9), 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.9, 0.7); ctx.set_line_width(3); ctx.stroke()
        steam(ctx, 440, 760, t, 3, 0.45 * fire)
    ctx.restore()
    nd_ = sum(1 for d in drops if d > 0.6)
    if 0 < oil < 1: counter(ctx, 1, 0, "ÓLEO NA FRIGIDEIRA", (t - n0) * 2)
    elif nd_ and t < s0: counter(ctx, nd_, 3, "FATIAS", (t - n0) * 2)
    if 0 < oil < 1:   # oil bottle pouring
        bottle(ctx, 760, 700, -1.9 * math.sin(clamp(oil / 0.3) * math.pi / 2) * (1 if oil < 0.85 else (1 - oil) / 0.15))
        if 0.25 < oil < 0.85: stream(ctx, 620, 690, 540, 960, hexc('f2c94c'), 14)
    scared = t > s2
    jump_back = ease_out((t - s2) / 0.3) if scared else 0
    draw_ovinho(ctx, HOST_O - 60 * jump_back, FLOOR, t, 'scared' if scared else 'happy', talk=speaking("fry", t, "ovinho"),
                fan=not scared and t > n0 + 1, sweat=t > n0 + 1,
                jump=abs(math.sin((t - s2) * 10)) * 40 * (1 - clamp((t - s2) / 1.0)) if scared else 0)
    cs = speaking("fry", t, "canela")
    draw_canela(ctx, HOST_C, FLOOR, t, 'shout' if t > s2 and cs else ('diva' if t < ne else 'smug'),
                talk=cs, pose='point' if scared else 'hip')
    draw_dialogue(ctx, "fry", t)

def s_sugar(ctx, t, T):
    draw_bg(ctx, t)
    header(ctx, t, "PASSO 5", "Escorra no papel e passe no açúcar com canela")
    n0, nd, ne = Ln("sugar", 0); s0, d0, e0 = Ln("sugar", 1); s1, d1, e1 = Ln("sugar", 2); s2 = Ln("sugar", 3)[0]
    np_ = narr_progress("sugar", t)
    sugar_lvl = clamp((np_ - 0.45) / 0.3)
    roll = [clamp((t - (s0 + 0.6 + k * 0.6)) / 0.6) for k in range(3)]
    props_on(ctx)
    towel_plate(ctx, 300, 860)
    sugar_dish(ctx, 780, 860, sugar_lvl)
    if 0.4 < np_ < 0.8:   # sugar bag pouring
        ctx.save(); ctx.translate(860, 650); ctx.rotate(-1.0)
        rrect(ctx, -60, -90, 120, 170, 16); fill_stroke(ctx, (1, 1, 1), 6)
        text_c(ctx, "AÇÚCAR", 0, 10, 26, BLUE); ctx.restore()
        stream(ctx, 790, 640, 780, 845, (1, 1, 1), 16)
    for i in range(3):
        r = roll[i]
        x0, y0 = 220 + i * 80, 830
        if r <= 0:
            slice_face(ctx, x0, y0, 0.8, fried=0.9, seed=20 + i, t=t, mood='happy')
            if t < n0 + nd * 0.45:   # oil dripping onto the paper
                ph = (t * 2 + i * 0.3) % 1
                ctx.set_source_rgba(*hexc('e8b84a'), 1 - ph); ellipse(ctx, x0, y0 + 30 + ph * 20, 5, 7); ctx.fill()
        else:
            xx = lerp(x0, 780 + (i - 1) * 90, ease_out(r)); yy = lerp(y0, 835, r) - math.sin(r * math.pi) * 120
            slice_face(ctx, xx, yy, 0.85, rot=r * 6.28, fried=0.9, sugar=clamp(r * 1.3), seed=20 + i, t=t,
                       mood='proud', shades=clamp((r - 0.8) / 0.2))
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


def s_end(ctx, t, T):
    draw_bg(ctx, t)
    p = back_out(clamp(t / 0.6))
    ctx.save(); ctx.translate(W / 2, 330); ctx.scale(p, p); ctx.rotate(-0.04)
    text_c(ctx, "RECEITA PRONTA!", 0, 0, 104, RED, outline=(1, 1, 1), ow=24)
    q = back_out(clamp((t - 0.5) / 0.5))
    ctx.scale(q, q); text_c(ctx, "Rabanada para sua festa", 0, 110, 64, GREEN, outline=(1, 1, 1), ow=18); ctx.restore()
    s0 = Ln("end", 0)[0]
    props_on(ctx)
    ellipse(ctx, 540, 880, 300, 60); fill_stroke(ctx, (1, 1, 1), 6)
    rows = [(-110, 830), (0, 830), (110, 830), (-55, 760), (55, 760), (0, 690)]
    for i, row in enumerate(rows):
        q = back_out(clamp((t - 0.2 - i * 0.12) / 0.3))
        if q <= 0: continue
        dance = math.sin(t * 7 + i) * 8
        slice_face(ctx, 540 + row[0], row[1] - (1 - q) * 300 - abs(dance), 0.95 if i < 5 else 1.15,
                   rot=(i - 3) * 0.08 + dance * 0.01, fried=0.9, sugar=1, seed=30 + i, t=t, mood='proud',
                   talk=(i == 5 and speaking("end", t, "pao")), shades=1 if i != 5 else 0)
    for i in range(8):
        a = 0.5 + 0.5 * math.sin(t * 6 + i * 1.3); ang = i / 8 * 2 * math.pi
        sparkle(ctx, 540 + 330 * math.cos(ang), 780 + 170 * math.sin(ang), 24 * a + 8, a)
    steam(ctx, 540, 640, t, 2, 0.4)
    ctx.restore()
    draw_lata(ctx, 548, FLOOR + 10, t, 0.78, 'joy', jump=abs(math.sin(t * 6 + 2)) * 45)
    draw_ovinho(ctx, HOST_O - 20, FLOOR, t, 'happy', talk=speaking("end", t, "ovinho"), jump=abs(math.sin(t * 5)) * 50,
                sugar=1, wave_arm=True)
    cl = speaking("end", t, "canela")
    draw_canela(ctx, HOST_C + 20, FLOOR, t, 'laugh' if cl else 'diva', talk=cl, pose='kiss' if cl else 'hip',
                jump=abs(math.sin(t * 5 + 1)) * 30)
    draw_dialogue(ctx, "end", t)


SCENE_FUNCS = {"intro": s_intro, "ingr": s_ingr, "cut": s_cut, "milk": s_milk, "eggs": s_eggs,
               "fry": s_fry, "sugar": s_sugar, "end": s_end}

def sfx_events(Ln, starts, T):
    """Ln(cena, i) -> (inicio, duracao, fim) em segundos absolutos.
    kind: 'at' (início do som em t) | 'peak' (pico do som cai em t) | 'bed' (loop por dur, com fades)."""
    ev = [dict(sfx="pop", t=max(0, starts[n] - 0.12), gain=0.5) for n in ORDER[1:]]
    trip = Ln("intro", 0)[2] + 0.05
    ev += [dict(sfx="trip", t=trip + 0.35, gain=0.75, kind="peak"), dict(sfx="sparkle", t=trip + 0.4, gain=0.6)]
    # ingredientes: um 'pop' a cada item que aparece + lata
    n0, nd, _ = Ln("ingr", 0)
    ev += [dict(sfx="pop", t=n0 + nd * (i / 6 * 0.92), gain=0.35) for i in range(6)]
    ev.append(dict(sfx="pop", t=Ln("ingr", 1)[0] - 0.5, gain=0.6))
    c0, c1 = Ln("cut", 2)[0], Ln("cut", 3)[0] - 0.1
    ev.append(dict(sfx="chop", t=c0, gain=0.75, maxlen=c1 - c0))
    # leite: xícaras pulando + plop das fatias
    n0, nd, ne = Ln("milk", 0)
    for a in (0.02, 0.3):
        ev.append(dict(sfx="pop", t=n0 + nd * (a + 0.26 * 0.3), gain=0.45))
        ev.append(dict(sfx="plop", t=n0 + nd * (a + 0.26 * 0.6), gain=0.5, kind="peak"))
    le = Ln("milk", 1)[2]
    ev.append(dict(sfx="plop", t=le + 1.05 + (Ln("milk", 2)[0] - le - 1.1) * 0.35, gain=0.8, kind="peak"))
    # ovos: cada ovo pula e racha
    n0, nd, _ = Ln("eggs", 0)
    for k in range(3):
        ev.append(dict(sfx="crack", t=n0 + nd * (0.05 + k * 0.17 + 0.12 * 0.45), gain=0.7, kind="peak"))
    faint = Ln("eggs", 1)[2] + 0.05
    ev += [dict(sfx="faint", t=faint + 0.4, gain=0.7, kind="peak"), dict(sfx="crack", t=faint + 0.42, gain=0.8, kind="peak")]
    # fritura: chiado a partir do óleo
    n0, nd, _ = Ln("fry", 0)
    ev.append(dict(sfx="sizzle", t=starts["fry"] + 0.5 + nd * 0.3, gain=0.4, kind="bed", dur=T["fry"] - nd * 0.3 - 0.6))
    for k in range(3): ev.append(dict(sfx="plop", t=n0 + nd * (0.5 + k * 0.14 + 0.1), gain=0.4, kind="peak"))
    ev.append(dict(sfx="sparkle", t=Ln("sugar", 1)[0] - 0.2, gain=0.6))
    ev.append(dict(sfx="sparkle", t=starts["end"] + 0.2, gain=0.5))
    return ev
