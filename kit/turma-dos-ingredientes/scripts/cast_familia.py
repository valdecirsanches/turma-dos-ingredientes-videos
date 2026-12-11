"""ELENCO NOVO (2D) — "Família Gargalhada", série de piadas.
Vô Beto (avô meio surdo e exagerado), Vó Nena (avó doce e afiada), Tico (neto piadista) e Paçoca (o cachorro que ri).
Carregue depois de engine.py + dolls.py (exec no mesmo namespace)."""

# ------------------------------------------------------------ VÔ BETO
def _beto_torso(ctx, w, d):
    # suspensórios + gravata-borboleta
    ctx.set_source_rgb(*hexc('8a3a2a')); ctx.set_line_width(14)
    for side in (-1, 1):
        ctx.move_to(side * 46, -298); ctx.line_to(side * 52, -132); ctx.stroke()
    for side in (-1, 1):
        ctx.new_path(); ctx.arc(side * 52, -138, 7, 0, 2 * math.pi); ctx.set_source_rgb(*GOLD); ctx.fill()
    ctx.save(); ctx.translate(0, -292); ctx.rotate(0.08 * math.sin(w * 5))
    for side in (-1, 1):
        ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(side * 34, -16); ctx.line_to(side * 34, 16); ctx.close_path()
        fill_stroke(ctx, hexc('e0322b'), 4)
    ctx.new_path(); ctx.arc(0, 0, 9, 0, 2 * math.pi); fill_stroke(ctx, hexc('c0201c'), 3)
    ctx.set_source_rgb(1, 1, 1)
    for k in (-20, 20): ctx.arc(k, 0, 3.5, 0, 2 * math.pi); ctx.fill()
    ctx.restore()

def _beto_front(ctx, cy, w, d):
    # careca brilhando com tufos brancos dos lados
    for side in (-1, 1):
        for k in range(4):
            ctx.new_path(); ctx.arc(side * (100 + k * 4), cy - 40 + k * 22, 26, 0, 2 * math.pi)
            ctx.set_source_rgb(*hexc('f2f2f2')); ctx.fill_preserve(); ctx.set_source_rgb(*hexc('bdbdbd')); ctx.set_line_width(3); ctx.stroke()
    ctx.new_path(); ellipse(ctx, -36, cy - 78, 30, 12); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
    # três fios teimosos no topo que balançam
    ctx.set_source_rgb(*INK); ctx.set_line_width(4)
    for k in (-1, 0, 1):
        sw = math.sin(w * 4 + k) * 10
        ctx.move_to(k * 12, cy - 110); ctx.curve_to(k * 14 + sw, cy - 150, k * 30 + sw, cy - 160, k * 34 + sw * 1.5, cy - 140); ctx.stroke()

def _beto_face(ctx, cy, w, d, o):
    # óculos redondos
    for side in (-1, 1):
        ctx.new_path(); ctx.arc(side * 42, cy + 2, 40, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill_preserve()
        ctx.set_source_rgb(*hexc('5a3a1a')); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-4, cy); ctx.line_to(4, cy); ctx.stroke()
    # bigodão branco que pula quando fala
    my = cy + 58 - 10 * o
    ctx.save(); ctx.translate(0, my)
    for side in (-1, 1):
        ctx.new_path(); ctx.move_to(0, -6)
        ctx.curve_to(side * 30, -26, side * 70, -18, side * 84, 8 + 6 * math.sin(w * 3))
        ctx.curve_to(side * 64, 4, side * 40, 14, 0, 6); ctx.close_path()
        ctx.set_source_rgb(*hexc('f7f7f7')); ctx.fill_preserve(); ctx.set_source_rgb(*hexc('9e9e9e')); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

BETO = Doll("beto", hexc('e9b896'), hexc('6fa8dc'), hexc('5b5b6e'), hexc('6b3f22'))
BETO.torso, BETO.front, BETO.face, BETO.lip, BETO.brow = _beto_torso, _beto_front, _beto_face, hexc('8a3a2a'), hexc('d9d9d9')

# ------------------------------------------------------------ VÓ NENA
def _nena_torso(ctx, w, d):
    # casaquinho lilás com florzinhas + colar de pérolas
    ctx.new_path(); ctx.move_to(-20, -298); ctx.line_to(0, -200); ctx.line_to(20, -298); ctx.close_path()
    ctx.set_source_rgb(*hexc('ffffff')); ctx.fill()
    rnd = random.Random(2)
    for k in range(9):
        fx, fy = rnd.uniform(-70, 70), rnd.uniform(-270, -150)
        if abs(fx) < 22: continue
        for a in range(5):
            ang = a * 2 * math.pi / 5
            ctx.arc(fx + 7 * math.cos(ang), fy + 7 * math.sin(ang), 5, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('fff1f7')); ctx.fill()
        ctx.arc(fx, fy, 3.5, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('ffc83d')); ctx.fill()
    for k in range(11):
        a = math.pi * (0.15 + k * 0.07)
        ctx.new_path(); ctx.arc(52 * math.cos(a), -300 + 36 * math.sin(a), 7, 0, 2 * math.pi); fill_stroke(ctx, (1, 1, 1), 2)

def _nena_back(ctx, cy, w, d):
    # coque grande com duas agulhas de tricô
    ctx.save(); ctx.translate(0, cy - 120)
    for k, side in enumerate((-1, 1)):
        ctx.save(); ctx.rotate(side * 0.5 + 0.04 * math.sin(w * 3))
        ctx.set_source_rgb(*hexc('ff8fbd')); ctx.set_line_width(7); ctx.move_to(0, 10); ctx.line_to(0, -95); ctx.stroke()
        ctx.new_path(); ctx.arc(0, -98, 9, 0, 2 * math.pi); fill_stroke(ctx, hexc('ff5d8f'), 3); ctx.restore()
    ctx.new_path(); ctx.arc(0, 0, 58, 0, 2 * math.pi); fill_stroke(ctx, hexc('cfcfd6'), 6)
    ctx.set_source_rgb(*hexc('a9a9b3')); ctx.set_line_width(4)
    for k in range(3): ctx.new_path(); ctx.arc(0, 0, 18 + k * 13, 0.3 + k, 2.6 + k); ctx.stroke()
    ctx.restore()

def _nena_front(ctx, cy, w, d):
    ctx.new_path(); ctx.move_to(-122, cy + 10); ctx.curve_to(-130, cy - 120, 130, cy - 120, 122, cy + 10)
    ctx.curve_to(100, cy - 50, 40, cy - 70, 0, cy - 60); ctx.curve_to(-40, cy - 70, -100, cy - 50, -122, cy + 10); ctx.close_path()
    fill_stroke(ctx, hexc('cfcfd6'), 6)
    ctx.set_source_rgb(*hexc('a9a9b3')); ctx.set_line_width(4)
    for k in range(5): ctx.move_to(-80 + k * 40, cy - 92); ctx.curve_to(-70 + k * 40, cy - 70, -60 + k * 40, cy - 64, -50 + k * 40, cy - 58); ctx.stroke()

def _nena_face(ctx, cy, w, d, o):
    # óculos gatinho com cordinha
    for side in (-1, 1):
        ctx.new_path(); ctx.move_to(side * 6, cy - 6); ctx.curve_to(side * 20, cy - 34, side * 80, cy - 40, side * 92, cy - 30)
        ctx.curve_to(side * 84, cy + 30, side * 20, cy + 34, side * 6, cy - 6); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill_preserve(); ctx.set_source_rgb(*hexc('b0306a')); ctx.set_line_width(7); ctx.stroke()
        ctx.set_source_rgb(*GOLD); ctx.set_line_width(3)
        ctx.move_to(side * 92, cy - 20); ctx.curve_to(side * 120, cy + 60, side * 100, cy + 160, side * 60, cy + 175); ctx.stroke()
    # pintinha charmosa
    ctx.arc(62, cy + 58, 4, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('5a3a2a')); ctx.fill()

NENA = Doll("nena", hexc('f1c7a8'), hexc('b18cff'), hexc('7a5aa6'), hexc('d9302c'))
NENA.torso, NENA.back, NENA.front, NENA.face, NENA.lip, NENA.brow = _nena_torso, _nena_back, _nena_front, _nena_face, hexc('d1456e'), hexc('9a9aa6')

# ------------------------------------------------------------ TICO (neto)
def _tico_torso(ctx, w, d):
    ctx.save(); ctx.new_path(); ctx.move_to(-78, -300); ctx.curve_to(-96, -230, -100, -170, -86, -128)
    ctx.line_to(86, -128); ctx.curve_to(100, -170, 96, -230, 78, -300); ctx.close_path(); ctx.clip()
    for k in range(6):
        ctx.rectangle(-110, -300 + k * 30, 220, 15); ctx.set_source_rgb(*hexc('2f6fd6')); ctx.fill()
    ctx.restore()
    text_c(ctx, "HA", 0, -196, 40, hexc('ffd84d'), outline=INK, ow=6)

def _tico_front(ctx, cy, w, d):
    # cabelo crespinho + boné vermelho virado pra trás
    for k in range(11):
        a = math.pi * (1.02 + k / 10 * 0.96)
        ctx.arc(110 * math.cos(a), cy - 4 + 100 * math.sin(a), 24, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('1d120c')); ctx.fill()
    ctx.save(); ctx.translate(0, cy - 70)
    ctx.new_path(); ctx.arc(0, 0, 104, math.pi, 2 * math.pi); ctx.close_path(); fill_stroke(ctx, hexc('e0322b'), 6)
    ctx.new_path(); ctx.move_to(-96, -4); ctx.curve_to(-150, -6, -180, 10, -186, 24); ctx.curve_to(-150, 22, -110, 20, -90, 14); ctx.close_path()
    fill_stroke(ctx, hexc('c0201c'), 5)
    ctx.new_path(); ctx.arc(0, -102, 10, 0, 2 * math.pi); fill_stroke(ctx, hexc('ffd84d'), 3)
    ctx.restore()

def _tico_face(ctx, cy, w, d, o):
    ctx.set_source_rgba(*hexc('7a4a2a'), 0.8)
    for side in (-1, 1):
        for (fx2, fy2) in ((60, 26), (78, 34), (66, 44)): ctx.arc(side * fx2, cy + fy2, 3.4, 0, 2 * math.pi); ctx.fill()
    if o > 0.15:   # janelinha (dente que caiu)
        ctx.rectangle(-6, cy + 64, 12, 12); ctx.set_source_rgb(*hexc('6a1f1f')); ctx.fill()

TICO = Doll("tico", hexc('b77a4e'), hexc('ffd84d'), hexc('3b6cc4'), hexc('f2f2f2'), scale=0.85)
TICO.torso, TICO.front, TICO.face = _tico_torso, _tico_front, _tico_face

# ------------------------------------------------------------ PAÇOCA (cachorro que ri)
def draw_pacoca(ctx, x, y, t, s=1.0, laugh=0.0, wag=1.0, jump=0.0, look=0.0):
    w = t
    hop = jump + laugh * abs(math.sin(w * 14)) * 22
    ellipse(ctx, x, y + 4, 110 * s, 18 * s); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill()
    ctx.save(); ctx.translate(x, y - hop * s); ctx.scale(s, s)
    FUR, FUR2 = hexc('d9944a'), hexc('f3d2a0')
    # rabo abanando
    ctx.save(); ctx.translate(-110, -110); ctx.rotate(-0.6 + 0.5 * math.sin(w * 16) * wag)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(30); ctx.set_source_rgb(*INK); ctx.move_to(0, 0); ctx.curve_to(-30, -40, -20, -80, 10, -100); ctx.stroke()
    ctx.set_line_width(20); ctx.set_source_rgb(*FUR); ctx.move_to(0, 0); ctx.curve_to(-30, -40, -20, -80, 10, -100); ctx.stroke(); ctx.restore()
    # patas
    for k, px in enumerate((-80, -40, 40, 80)):
        ph = math.sin(w * 10 + k) * 6 * laugh
        rrect(ctx, px - 16, -70 + ph, 32, 70, 14); fill_stroke(ctx, FUR, 6)
        ellipse(ctx, px, -6, 24, 13); fill_stroke(ctx, FUR2, 5)
    # corpo
    ellipse(ctx, 0, -110, 125, 62); fill_stroke(ctx, FUR, 7)
    ellipse(ctx, 20, -96, 60, 30); ctx.set_source_rgb(*FUR2); ctx.fill()
    # coleira com plaquinha
    ctx.save(); ctx.translate(92, -150)
    ctx.set_source_rgb(*hexc('2f8f5b')); ctx.set_line_width(14); ctx.move_to(-30, -20); ctx.line_to(20, 20); ctx.stroke()
    ctx.new_path(); ctx.arc(-2, 18, 12, 0, 2 * math.pi); fill_stroke(ctx, GOLD, 3); ctx.restore()
    # cabeça
    ctx.save(); ctx.translate(120, -205); ctx.rotate(-0.1 + 0.25 * laugh * math.sin(w * 12) + look)
    for side in (-1, 1):   # orelhas caídas balançando
        ctx.save(); ctx.translate(side * 52, -40); ctx.rotate(side * (0.3 + 0.25 * math.sin(w * 8 + side)))
        ellipse(ctx, side * 10, 40, 26, 52); fill_stroke(ctx, hexc('8a5a2a'), 6); ctx.restore()
    ellipse(ctx, 0, 0, 78, 70); fill_stroke(ctx, FUR, 7)
    ellipse(ctx, 26, 30, 50, 36); fill_stroke(ctx, FUR2, 5)
    ellipse(ctx, 48, 14, 16, 12); ctx.set_source_rgb(*INK); ctx.fill()
    for side in (-1, 1):
        ex = -10 + side * 30
        if laugh > 0.3:
            ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.new_path(); ctx.arc(ex, -12, 14, 1.1 * math.pi, 1.9 * math.pi); ctx.stroke()
        else:
            ctx.new_path(); ctx.arc(ex, -12, 12, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.new_path(); ctx.arc(ex - 4, -16, 4, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    op = 0.2 + 0.8 * laugh * abs(math.sin(w * 14))
    ctx.new_path(); ctx.move_to(0, 46); ctx.curve_to(10, 46 + 40 * op, 60, 46 + 40 * op, 66, 40)
    ctx.curve_to(40, 50, 20, 50, 0, 46); ctx.close_path(); ctx.set_source_rgb(*hexc('6a1f1f')); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    if laugh > 0.2:   # língua pra fora
        ellipse(ctx, 34, 52 + 30 * op, 14, 18 * op + 4); fill_stroke(ctx, hexc('ff6f8f'), 4)
    ctx.restore()
    ctx.restore()
    if laugh > 0.3:
        for k in range(3):
            ph = (t * 1.5 + k / 3) % 1
            text_c(ctx, "HAHA", x + (150 + ph * 60) * s, y - (300 + ph * 160) * s, int(38 * s), hexc('ffd84d'), outline=INK, ow=6)

# ------------------------------------------------------------ POMBO-CORREIO com celular
def draw_pombo(ctx, x, y, t, s=1.0, typing=True, fly=0.0, bub_dx=120):
    ctx.save(); ctx.translate(x, y - abs(math.sin(t * 9)) * 20 * fly); ctx.scale(s, s)
    G, G2 = hexc('9aa3b5'), hexc('6e7891')
    for k in (-12, 12):
        ctx.set_source_rgb(*hexc('e8803a')); ctx.set_line_width(6); ctx.move_to(k, -10); ctx.line_to(k, 20); ctx.stroke()
    ellipse(ctx, 0, -60, 70, 52); fill_stroke(ctx, G, 6)
    ellipse(ctx, 6, -40, 40, 26); ctx.set_source_rgba(*hexc('7fb8a0'), 0.7); ctx.fill()
    ctx.save(); ctx.translate(-30, -70); ctx.rotate(-0.4 + (0.9 * math.sin(t * 20) if fly else 0))
    ellipse(ctx, -20, 0, 50, 24); fill_stroke(ctx, G2, 5); ctx.restore()
    ctx.new_path(); ctx.arc(46, -118, 36, 0, 2 * math.pi); fill_stroke(ctx, G, 6)
    ctx.new_path(); ctx.arc(56, -124, 10, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.new_path(); ctx.arc(58, -122, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.new_path(); ctx.move_to(78, -118); ctx.line_to(102, -110); ctx.line_to(78, -104); ctx.close_path(); fill_stroke(ctx, hexc('e8803a'), 4)
    # celularzinho
    ctx.save(); ctx.translate(30, -66); ctx.rotate(-0.2)
    rrect(ctx, -16, -28, 32, 54, 6); fill_stroke(ctx, hexc('222222'), 4)
    rrect(ctx, -11, -22, 22, 40, 3); ctx.set_source_rgb(*hexc('7fd3ff')); ctx.fill(); ctx.restore()
    ctx.restore()
    if typing:   # balão "digitando..."
        bx, by = x + bub_dx * s, y - 230 * s
        rrect(ctx, bx - 90 * s, by - 40 * s, 180 * s, 70 * s, 34 * s); fill_stroke(ctx, (1, 1, 1), 5)
        for k in range(3):
            a = 0.3 + 0.7 * max(0, math.sin(t * 6 - k * 0.8))
            ctx.new_path(); ctx.arc(bx - 40 * s + k * 40 * s, by - 5 * s - 8 * a * s, 12 * s, 0, 2 * math.pi)
            ctx.set_source_rgba(*hexc('8a8a8a'), 0.4 + 0.6 * a); ctx.fill()
