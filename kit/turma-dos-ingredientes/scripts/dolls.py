
# ================================================================ BONEQUINHOS HUMANOS (Tia Zezé e Juninho)
# Desenho 2D estilo "chibi": cabeça grande, corpo pequeno, braços com cinemática inversa (mão vai até um alvo),
# movimento constante (respira, balança, pisca, gesticula quando fala). Pés em (x, y).

def _ik(sx, sy, tx, ty, L1, L2, side):
    dx, dy = tx - sx, ty - sy
    d = max(1e-3, min(math.hypot(dx, dy), L1 + L2 - 1))
    th = math.atan2(dy, dx)
    al = math.acos(clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1))
    cands = [(sx + L1 * math.cos(th + al), sy + L1 * math.sin(th + al)),
             (sx + L1 * math.cos(th - al), sy + L1 * math.sin(th - al))]
    ex, ey = max(cands, key=lambda e: side * e[0] + 0.6 * e[1])
    hx, hy = ex + L2 * math.cos(math.atan2(ty - ey, tx - ex)), ey + L2 * math.sin(math.atan2(ty - ey, tx - ex))
    return (ex, ey), (hx, hy)

def arm_target(pose, side, t, talk=0.0, seed=0.0):
    """alvo da mão (coordenadas locais, pés em 0,0) para cada pose"""
    s = side; w = t + seed
    if pose == "rest":   return (s * (105 + 6 * math.sin(w * 2)), -150 + 6 * math.cos(w * 2.3))
    if pose == "hip":    return (s * 92, -175)
    if pose == "up":     return (s * (150 + 15 * math.sin(w * 9)), -500 + 25 * math.sin(w * 11 + s))
    if pose == "wave":   return (s * (175 + 25 * math.sin(w * 12)), -450 + 15 * math.cos(w * 12))
    if pose == "talk":   return (s * (150 + 35 * math.sin(w * 5 + s)), -250 + 40 * math.sin(w * 3.7 + 2 * s))
    if pose == "face":   return (s * 42, -400 + 6 * math.sin(w * 20))
    if pose == "heart":  return (s * 28, -255 + 5 * math.sin(w * 4))
    if pose == "front":  return (s * 160, -250)
    if pose == "fan":    return (s * (165 + 10 * math.sin(w * 16)), -380 + 40 * math.sin(w * 16))
    if pose == "dance":  return (s * (160 + 30 * math.sin(w * 8)), -380 + 120 * math.sin(w * 8 + (1 if s > 0 else 0) * math.pi))
    if pose == "mouth":  return (s * 20, -365 + 8 * math.sin(w * 14))
    return (s * 105, -150)

class Doll:
    def __init__(self, name, skin, shirt, pants, shoes, scale=1.0):
        self.name, self.skin, self.shirt, self.pants, self.shoes, self.s = name, skin, shirt, pants, shoes, scale
        self.hands = {}

def draw_doll(ctx, d, x, y, t, s=None, mood="happy", talk=False, armL="rest", armR="rest", targetL=None, targetR=None,
              look=(0, 0), lean=0.0, rot=0.0, jump=0.0, bounce=1.0, tears=0.0, sweat=False, cheeks_full=0.0,
              walk=0.0, seed=0.0, hold=None, explode=0.0):
    """desenha o bonequinho; devolve posições (mundo) das mãos em d.hands['L'/'R'].
    targetL/R: alvo absoluto (mundo) para a mão, substitui a pose. hold: função(ctx, hx, hy) desenhada na mão direita.
    explode (0..1): reação EXPLOSIVA — o boneco infla, treme, pula, solta fumaça pelas orelhas e marca de raiva."""
    s = s or d.s
    tk = talk_amt(t + seed, talk)
    w = t + seed
    hop = abs(math.sin(w * 3.1)) * 10 * bounce + jump + explode * abs(math.sin(w * 18)) * 40
    squash = 1 + 0.06 * math.cos(w * 6.2) * min(bounce, 2) + 0.12 * explode * math.sin(w * 36)
    breath = 1 + 0.015 * math.sin(w * 2.2)
    sway = 0.035 * math.sin(w * 1.7) * bounce + lean + (0.05 * math.sin(w * 9) if talk else 0)
    # sombra
    ellipse(ctx, x, y + 4, 120 * s * (1 - min(jump, 300) / 700), 20 * s); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill()
    shx = explode * 9 * math.sin(w * 63)
    ctx.save(); ctx.translate(x + shx * s, y - hop * s); ctx.rotate(rot + explode * 0.05 * math.sin(w * 41))
    ctx.scale(s * (2 - squash) ** 0.5, s * squash)
    M = ctx.get_matrix()
    # pernas (com passada quando caminha)
    for side in (-1, 1):
        ph = math.sin(w * 12 + (0 if side < 0 else math.pi)) * walk
        fx, fy = side * 38 + ph * 30, -4 - max(0, ph) * 18
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(40); ctx.set_source_rgb(*INK)
        ctx.move_to(side * 34, -150); ctx.line_to(fx, fy - 20); ctx.stroke()
        ctx.set_line_width(30); ctx.set_source_rgb(*d.pants)
        ctx.move_to(side * 34, -150); ctx.line_to(fx, fy - 20); ctx.stroke()
        ellipse(ctx, fx + side * 12, fy - 6, 40, 20); fill_stroke(ctx, d.shoes, 6)
    ctx.save(); ctx.translate(0, -150); ctx.rotate(sway); ctx.scale(1, breath); ctx.translate(0, 150)
    if d.name == "lia":   # cabelo comprido atrás do corpo
        cyh = -440; sw2 = math.sin(w * 2.2) * 8
        ctx.new_path(); ctx.move_to(-132, cyh - 30); ctx.curve_to(-150, cyh - 170, 150, cyh - 170, 132, cyh - 30)
        ctx.curve_to(150, cyh + 60, 165 + sw2, cyh + 150, 128 + sw2, cyh + 205); ctx.line_to(-128 + sw2, cyh + 205)
        ctx.curve_to(-165 + sw2, cyh + 150, -150, cyh + 60, -132, cyh - 30); ctx.close_path()
        ctx.set_source_rgb(*hexc('e39b55')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # tronco
    ctx.new_path(); ctx.move_to(-78, -300); ctx.curve_to(-96, -230, -100, -170, -86, -128)
    ctx.line_to(86, -128); ctx.curve_to(100, -170, 96, -230, 78, -300); ctx.close_path()
    fill_stroke(ctx, d.shirt, 7)
    if d.name == "zeze":   # avental vermelho de bolinhas
        ctx.new_path(); ctx.move_to(-58, -262); ctx.line_to(58, -262); ctx.line_to(72, -132); ctx.line_to(-72, -132); ctx.close_path()
        fill_stroke(ctx, hexc('d9302c'), 5)
        ctx.set_source_rgb(1, 1, 1)
        for i in range(4):
            for j in range(3):
                ctx.arc(-40 + i * 27 + (j % 2) * 12, -240 + j * 38, 5, 0, 2 * math.pi); ctx.fill()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.move_to(-52, -262); ctx.line_to(-30, -305); ctx.move_to(52, -262); ctx.line_to(30, -305); ctx.stroke()
    elif d.name == "lia":   # avental rosa de bolinhas/corações com babado + mangas bufantes lilás
        for side in (-1, 1):
            ctx.new_path(); ctx.arc(side * 82, -282, 40, 0, 2 * math.pi); fill_stroke(ctx, d.shirt, 6)
        ctx.new_path(); ctx.move_to(-56, -268); ctx.line_to(56, -268); ctx.line_to(74, -130); ctx.line_to(-74, -130); ctx.close_path()
        fill_stroke(ctx, hexc('ffb3d1'), 5)
        for i in range(4):
            for j in range(3):
                hx_, hy_ = -38 + i * 25 + (j % 2) * 12, -238 + j * 36
                ctx.move_to(hx_, hy_ + 5); ctx.curve_to(hx_ - 9, hy_ - 2, hx_ - 4, hy_ - 9, hx_, hy_ - 4)
                ctx.curve_to(hx_ + 4, hy_ - 9, hx_ + 9, hy_ - 2, hx_, hy_ + 5); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        for k in range(7):   # babado
            ctx.new_path(); ctx.arc(-66 + k * 22, -130, 12, 0, math.pi); ctx.set_source_rgb(*hexc('ff8fbd')); ctx.fill()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.move_to(-50, -268); ctx.line_to(-30, -305); ctx.move_to(50, -268); ctx.line_to(30, -305); ctx.stroke()
    elif getattr(d, "torso", None):   # elenco novo: roupa própria
        d.torso(ctx, w, d)
    else:   # camiseta com estampa de estrela
        star(ctx, 0, -220, 26, (1, 0.85, 0.2))
    # braços (IK)
    hands = {}
    for side, pose, tgt in ((-1, armL, targetL), (1, armR, targetR)):
        sx, sy = side * 70, -280
        if tgt is not None:
            # alvo em coordenadas do mundo -> locais
            inv = ctx.get_matrix(); inv.invert(); tx, ty = inv.transform_point(*tgt)
        else:
            tx, ty = arm_target(pose, side, t, tk, seed + side)
        (ex, ey), (hx, hy) = _ik(sx, sy, tx, ty, 95, 90, side)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_width(36); ctx.set_source_rgb(*INK); ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        ctx.set_line_width(24); ctx.set_source_rgb(*d.skin); ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.line_to(hx, hy); ctx.stroke()
        ctx.set_line_width(26); ctx.set_source_rgb(*d.shirt); ctx.move_to(sx, sy); ctx.line_to(sx + (ex - sx) * 0.45, sy + (ey - sy) * 0.45); ctx.stroke()
        ctx.new_path(); ctx.arc(hx, hy, 22, 0, 2 * math.pi); fill_stroke(ctx, d.skin, 6)
        hands["L" if side < 0 else "R"] = ctx.user_to_device(hx, hy)
    # cabeça
    hb = math.sin(w * 4) * 3 + (math.sin(w * 13) * 4 if talk else 0)
    ctx.save(); ctx.translate(0, -315); ctx.rotate(0.06 * math.sin(w * 2.1) + (0.08 * math.sin(w * 7) if talk else 0)); ctx.translate(0, 315 + hb)
    cy = -440
    if d.name == "zeze":   # cabelão cacheado atrás
        rnd = random.Random(3)
        for k in range(26):
            a = rnd.uniform(-math.pi * 1.05, 0.05); r = rnd.uniform(130, 175)
            ctx.arc(r * math.cos(a) * 1.05, cy + 20 + r * math.sin(a) * 0.95, rnd.uniform(38, 58), 0, 2 * math.pi)
            ctx.set_source_rgb(*hexc('2b1a12')); ctx.fill()
        for k in range(10):
            a = math.pi * (0.1 + 0.08 * k); ctx.arc(150 * math.cos(a) * (1 if k < 5 else -1), cy + 40 + 60 * math.sin(a), 40, 0, 2 * math.pi)
            ctx.set_source_rgb(*hexc('2b1a12')); ctx.fill()
    if getattr(d, "back", None): d.back(ctx, cy, w, d)
    ellipse(ctx, 0, cy, 118, 112); fill_stroke(ctx, d.skin, 7)
    # orelhas
    for side in (-1, 1):
        if d.name == "lia" or getattr(d, "no_ears", False): continue
        ellipse(ctx, side * 116, cy + 10, 18, 26); fill_stroke(ctx, d.skin, 5)
        if d.name == "zeze":   # argolas que balançam
            sw = math.sin(w * 6 + side) * 0.3
            ctx.save(); ctx.translate(side * 118, cy + 34); ctx.rotate(sw)
            ctx.new_path(); ctx.arc(0, 26, 22, 0, 2 * math.pi); ctx.set_line_width(7); ctx.set_source_rgb(*GOLD); ctx.stroke(); ctx.restore()
    # cabelo da frente
    if d.name == "zeze":
        for k in range(9):
            a = math.pi * (1.08 + k * 0.105)
            ctx.arc(108 * math.cos(a), cy - 10 + 100 * math.sin(a), 30, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('2b1a12')); ctx.fill()
        # lenço vermelho com laço
        ctx.save(); ctx.translate(0, cy - 92); ctx.rotate(-0.1)
        rrect(ctx, -110, -22, 220, 40, 18); fill_stroke(ctx, hexc('e0322b'), 5)
        bw = math.sin(w * 5) * 0.15
        for side in (-1, 1):
            ctx.save(); ctx.translate(side * 10 + 40, -26); ctx.rotate(side * (0.5 + bw))
            ellipse(ctx, side * 34, -10, 40, 24); fill_stroke(ctx, hexc('e0322b'), 5); ctx.restore()
        ctx.arc(40, -26, 14, 0, 2 * math.pi); fill_stroke(ctx, hexc('c0201c'), 4)
        ctx.set_source_rgb(1, 1, 1)
        for k in range(6): ctx.arc(-90 + k * 36, -2, 5, 0, 2 * math.pi); ctx.fill()
        ctx.restore()
    elif d.name == "lia":
        HAIR = hexc('e39b55'); HAIR2 = hexc('c97c3a')
        # franja de lado
        ctx.new_path(); ctx.move_to(-120, cy - 10); ctx.curve_to(-120, cy - 140, 110, cy - 150, 124, cy - 20)
        ctx.curve_to(80, cy - 70, 10, cy - 90, -40, cy - 60); ctx.curve_to(-70, cy - 40, -100, cy - 10, -120, cy - 10); ctx.close_path()
        ctx.set_source_rgb(*HAIR); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.set_source_rgb(*HAIR2); ctx.set_line_width(4)
        for k in range(4): ctx.move_to(-60 + k * 40, cy - 110); ctx.curve_to(-40 + k * 40, cy - 90, -20 + k * 40, cy - 80, -10 + k * 40, cy - 66); ctx.stroke()
        # trança caindo no ombro direito (balança)
        bsw = math.sin(w * 2.6) * 10
        for k in range(7):
            bx, by = 96 + k * 4 + bsw * (k / 6), cy + 70 + k * 46
            ellipse(ctx, bx, by, 34 - k * 2, 28); ctx.set_source_rgb(*(HAIR if k % 2 == 0 else HAIR2)); ctx.fill_preserve()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        bx, by = 96 + 7 * 4 + bsw, cy + 70 + 7 * 46 - 10
        for a in range(5):   # florzinha na ponta da trança
            ang = a * 2 * math.pi / 5; ellipse(ctx, bx + math.cos(ang) * 12, by + math.sin(ang) * 12, 9, 9); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.arc(bx, by, 6, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('ffd23f')); ctx.fill()
        # margarida no cabelo
        fx_, fy_ = -78, cy - 92
        for a in range(8):
            ang = a * math.pi / 4 + w * 0.3
            ctx.save(); ctx.translate(fx_ + math.cos(ang) * 18, fy_ + math.sin(ang) * 18); ctx.rotate(ang)
            ellipse(ctx, 0, 0, 14, 7); fill_stroke(ctx, (1, 1, 1), 3); ctx.restore()
        ctx.new_path(); ctx.arc(fx_, fy_, 11, 0, 2 * math.pi); fill_stroke(ctx, hexc('ffc83d'), 3)
    elif getattr(d, "front", None):
        d.front(ctx, cy, w, d)
    else:
        rnd = random.Random(5)
        for k in range(14):
            a = math.pi * (1.0 + k / 13.0)
            ctx.arc(112 * math.cos(a) + rnd.uniform(-8, 8), cy - 6 + 104 * math.sin(a) + rnd.uniform(-6, 6), rnd.uniform(26, 36), 0, 2 * math.pi)
            ctx.set_source_rgb(*hexc('241812')); ctx.fill()
        # gorro de Papai Noel torto com pompom balançando
        ctx.save(); ctx.translate(-6, cy - 96); ctx.rotate(-0.22)
        sw = math.sin(w * 3) * 14
        ctx.move_to(-110, 10); ctx.curve_to(-80, -110, 60, -150, 160 + sw, -60)
        ctx.curve_to(110, -40, 90, -10, 110, 10); ctx.close_path(); fill_stroke(ctx, RED, 6)
        ctx.new_path(); ctx.arc(168 + sw, -58, 24, 0, 2 * math.pi); fill_stroke(ctx, (1, 1, 1), 5)
        rrect(ctx, -124, -10, 248, 40, 20); fill_stroke(ctx, (1, 1, 1), 5)
        ctx.restore()
    # rosto
    b = blink_at(t, seed + (0.4 if d.name == "zeze" else 1.6))
    ex0, ey0 = 42, cy + 2
    lx, ly = look
    for side in (-1, 1):
        exx = side * ex0
        if mood in ("laugh", "cry", "closed"):
            ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.new_path()
            if mood == "cry": ctx.arc(exx, ey0 + 8, 20, 1.15 * math.pi, 1.85 * math.pi)
            else: ctx.arc(exx, ey0 + 6, 20, 1.1 * math.pi, 1.9 * math.pi)
            ctx.stroke()
        elif mood == "dizzy":
            spiral_eye(ctx, exx, ey0, 26, t, side)
        else:
            big = 1.25 if mood in ("shock", "scared") else 1.0
            ellipse(ctx, exx, ey0, 26 * big, 32 * big * (1 - 0.9 * b)); fill_stroke(ctx, (1, 1, 1), 5)
            if b < 0.5:
                px, py = exx + lx * 8 + 2 * side, ey0 + ly * 8 + 4
                if d.name == "lia":
                    ctx.arc(px, py, 19, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('9a6a2e')); ctx.fill()
                ctx.arc(px, py, (11 if d.name == "lia" else 14) * (0.8 if big > 1 else 1), 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
                ctx.arc(px - 5, py - 6, 5, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            if d.name == "lia":   # cílios
                ctx.set_source_rgb(*INK); ctx.set_line_width(5)
                for k in range(3):
                    ctx.move_to(exx + side * (10 + k * 8), ey0 - 30 * big + 2); ctx.line_to(exx + side * (16 + k * 12), ey0 - 30 * big - 14); ctx.stroke()
        # sobrancelhas expressivas
        ctx.set_source_rgb(*(hexc('a8622c') if d.name == "lia" else getattr(d, "brow", hexc('241812')))); ctx.set_line_width(8 if d.name == "lia" else 11); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        up = {"shock": 26, "scared": 20, "happy": 8, "laugh": 10, "angry": -6, "cry": 6, "sly": 0}.get(mood, 4)
        tilt = {"angry": 14, "cry": -16, "scared": -10, "sly": 8 * side}.get(mood, 0)
        base = ey0 - 44 - up
        ctx.move_to(exx - 26, base + side * tilt / 2); ctx.line_to(exx + 26, base - side * tilt / 2); ctx.stroke()
    # bochechas
    for side in (-1, 1):
        ellipse(ctx, side * 72, cy + 42, 22 + 10 * cheeks_full, 12 + 8 * cheeks_full)
        ctx.set_source_rgba(*hexc('ff6f6f'), 0.45 + 0.3 * cheeks_full); ctx.fill()
    if d.name == "lia":   # sardinhas
        ctx.set_source_rgba(*hexc('c9804a'), 0.8)
        for side in (-1, 1):
            for (fx2, fy2) in ((60, 26), (78, 34), (66, 44), (86, 22)): ctx.arc(side * fx2, cy + fy2, 3.2, 0, 2 * math.pi); ctx.fill()
    # nariz
    ellipse(ctx, 0, cy + 30, 13, 10); ctx.set_source_rgba(*mix(d.skin, INK, 0.35), 1); ctx.fill()
    # boca (sincronia labial)
    my = cy + 68
    lip = hexc('b3242c') if d.name == "zeze" else (hexc('e0457b') if d.name == "lia" else getattr(d, "lip", INK))
    o = tk
    if mood in ("shock", "scared"): o = max(o, 0.65)
    if mood == "laugh": o = max(o, 0.75)
    if cheeks_full > 0.3:
        ellipse(ctx, 0, my, 22, 10); ctx.set_source_rgb(*hexc('7a2a20')); ctx.fill()
        for k in range(4): ctx.set_source_rgb(*hexc('e8b84a')); ctx.rectangle(-18 + k * 10, my - 2 + (k % 2) * 6, 14, 3); ctx.fill()
    elif o > 0.05:
        ww = 44 if mood != "shock" else 30
        ctx.new_path(); ctx.move_to(-ww, my - 4); ctx.curve_to(-ww * 0.8, my + 60 * o + 6, ww * 0.8, my + 60 * o + 6, ww, my - 4)
        ctx.curve_to(ww * 0.5, my + 4, -ww * 0.5, my + 4, -ww, my - 4); ctx.close_path()
        ctx.set_source_rgb(*hexc('6a1f1f')); ctx.fill_preserve(); ctx.set_source_rgb(*lip); ctx.set_line_width(7); ctx.stroke()
        rrect(ctx, -ww * 0.55, my - 2, ww * 1.1, 12, 4); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ellipse(ctx, 0, my + 40 * o, 18, 10 * o + 2); ctx.set_source_rgb(*hexc('e2626b')); ctx.fill()
    elif mood in ("cry", "angry"):
        ctx.new_path(); ctx.arc(0, my + 26, 30, 1.15 * math.pi, 1.85 * math.pi); ctx.set_line_width(8); ctx.set_source_rgb(*lip); ctx.stroke()
    elif mood == "sly":
        ctx.move_to(-30, my + 6); ctx.curve_to(-10, my + 18, 20, my + 12, 36, my - 8); ctx.set_line_width(8); ctx.set_source_rgb(*lip); ctx.stroke()
    else:
        ctx.new_path(); ctx.arc(0, my - 14, 40, 0.2 * math.pi, 0.8 * math.pi); ctx.set_line_width(8); ctx.set_source_rgb(*lip); ctx.stroke()
    if getattr(d, "face", None): d.face(ctx, cy, w, d, o)
    if explode > 0.05:   # fumaça pelas orelhas + marca de raiva + cabelo arrepiado
        for side in (-1, 1):
            for k in range(3):
                ph = (t * 2.2 + k / 3) % 1
                ctx.set_source_rgba(1, 1, 1, 0.85 * (1 - ph) * explode)
                ctx.arc(side * (130 + ph * 90), cy - 10 - ph * 120, 18 + ph * 26, 0, 2 * math.pi); ctx.fill()
        ctx.save(); ctx.translate(70, cy - 70); ctx.scale(explode, explode); ctx.set_source_rgb(*RED); ctx.set_line_width(9)
        for a in range(4):
            ctx.save(); ctx.rotate(a * math.pi / 2); ctx.move_to(6, -6); ctx.curve_to(10, -22, 24, -22, 26, -8); ctx.stroke(); ctx.restore()
        ctx.restore()
    ctx.restore()   # cabeça
    ctx.restore()   # tronco
    ctx.restore()   # corpo
    # lágrimas em chafariz e suor (no mundo)
    if tears > 0:
        hx0, hy0 = x, y - hop * s - 440 * s
        for side in (-1, 1):
            for k in range(8):
                ph = (t * 1.8 + k / 8) % 1
                px = hx0 + side * (42 + ph * 170) * s; py = hy0 - math.sin(ph * math.pi) * 70 * s + ph * 90 * s
                ctx.set_source_rgba(*TEAR, 0.9 * tears * (1 - ph * 0.5)); ctx.arc(px, py, 11 * s * (1 - ph * 0.4), 0, 2 * math.pi); ctx.fill()
    if sweat:
        for i, (dx, dy) in enumerate([(-130, -520), (135, -540)]):
            ph = (t * 1.6 + i * 0.5) % 1; sx_, sy_ = x + dx * s, y + (dy + ph * 70) * s
            ctx.set_source_rgba(*hexc('5ab8ff'), 1 - ph); ellipse(ctx, sx_, sy_, 10 * s, 15 * s); ctx.fill()
    d.hands = hands
    if hold: hold(ctx, *hands["R"])
    return hands

ZEZE = Doll("zeze", hexc('9a6440'), hexc('f29a2e'), hexc('3a3f8f'), hexc('d9302c'))
LIA = Doll("lia", hexc('f6d2bd'), hexc('c9a6e8'), hexc('f6d2bd'), hexc('ff8fbd'))
JUNINHO = Doll("juninho", hexc('d29a6c'), hexc('2f9a4f'), hexc('3b6cc4'), hexc('f2f2f2'))

def croc_bag(ctx, x, y, s=1.0, rot=0.0, open_=True):
    """pacote genérico de batata palha (sem marca real)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-48, -70); ctx.line_to(48, -70); ctx.line_to(56, 70); ctx.line_to(-56, 70); ctx.close_path()
    fill_stroke(ctx, hexc('ffcf2e'), 6)
    rrect(ctx, -40, -40, 80, 42, 18); fill_stroke(ctx, hexc('e0322b'), 4)
    text_c(ctx, "CROC!", 0, -10, 24, hexc('ffe14d'))
    if open_:
        ctx.set_source_rgb(*hexc('e8a93a')); ctx.set_line_width(5)
        for k in range(7): ctx.move_to(-30 + k * 10, -66); ctx.line_to(-38 + k * 13, -100 - (k % 3) * 8); ctx.stroke()
    ctx.restore()


def chinelo(ctx, x, y, rot=0.0, s=1.0):
    """o chinelo da Tia Zezé (arma familiar clássica)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 34, 78); fill_stroke(ctx, hexc('2f7de1'), 6)
    ellipse(ctx, 0, 4, 26, 66); ctx.set_source_rgb(*hexc('ffd84d')); ctx.fill()
    ctx.set_source_rgb(*hexc('2f7de1')); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-24, 10); ctx.line_to(0, -40); ctx.line_to(24, 10); ctx.stroke()
    ctx.restore()

def chinelo_throw(ctx, p, a, b, h=260):
    """chinelo voando girando de a até b (p 0..1) — use com sfx 'trip' no impacto"""
    if p <= 0 or p >= 1: return
    x = lerp(a[0], b[0], p); y = lerp(a[1], b[1], p) - math.sin(p * math.pi) * h
    chinelo(ctx, x, y, rot=p * 14, s=0.9)

def bonk(ctx, x, y, t, t0):
    """estrela de impacto 'POF!' onde o chinelo acerta"""
    u = t - t0
    if 0 <= u < 0.6:
        q = back_out(clamp(u / 0.15)) * (1 - max(0, u - 0.4) / 0.2)
        ctx.save(); ctx.translate(x, y); ctx.scale(q, q); star(ctx, 0, 0, 70, (1, 0.9, 0.3))
        text_c(ctx, "POF!", 0, 16, 46, RED, outline=(1, 1, 1), ow=10); ctx.restore()
