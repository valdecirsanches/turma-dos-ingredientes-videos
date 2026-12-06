import cairo, math, random, subprocess, sys, os

W, H, FPS = 1080, 1920, 30
FONT = "Poppins"

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in_out(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def back_out(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def lerp(a, b, t): return a + (b - a) * t
def mix(c1, c2, t): return tuple(lerp(a, b, t) for a, b in zip(c1, c2))
def hexc(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

INK = hexc('3b2418')
CREAM = hexc('fff4e2')
RED = hexc('d93a32')
GREEN = hexc('2f8f5b')
GOLD = hexc('f2b43c')
CRUST = hexc('c98a3a')
CRUMB = hexc('f6e3b8')
FRIED = hexc('d0892e')

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()

def ellipse(ctx, cx, cy, rx, ry):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry)
    ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

def fill_stroke(ctx, fill, lw=6, stroke=INK):
    ctx.set_source_rgb(*fill); ctx.fill_preserve()
    ctx.set_line_width(lw); ctx.set_source_rgb(*stroke); ctx.stroke()

def font(ctx, size, bold=True):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def wrap(ctx, text, maxw):
    lines = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split(' '):
            test = (cur + ' ' + w).strip()
            if ctx.text_extents(test).x_advance > maxw and cur:
                lines.append(cur); cur = w
            else:
                cur = test
        lines.append(cur)
    return lines

def text_c(ctx, text, cx, y, size, color=INK, bold=True, outline=None, ow=10):
    font(ctx, size, bold)
    e = ctx.text_extents(text)
    x = cx - e.x_advance / 2
    if outline:
        ctx.move_to(x, y); ctx.text_path(text)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_width(ow); ctx.set_source_rgb(*outline); ctx.stroke()
    ctx.move_to(x, y); ctx.set_source_rgb(*color); ctx.show_text(text)

# ---------------------------------------------------------------- background
random.seed(3)
SNOW = [(random.uniform(0, W), random.uniform(0, H), random.uniform(3, 7), random.uniform(20, 50)) for _ in range(40)]

def draw_bg(ctx, t):
    # wall
    g = cairo.LinearGradient(0, 0, 0, 1350)
    g.add_color_stop_rgb(0, *hexc('fde9cf')); g.add_color_stop_rgb(1, *hexc('f7d9b4'))
    ctx.set_source(g); ctx.rectangle(0, 0, W, 1360); ctx.fill()
    # tiles
    ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(3)
    for y in range(640, 1360, 90):
        ctx.move_to(0, y); ctx.line_to(W, y)
    for i, y in enumerate(range(640, 1360, 90)):
        off = 45 if i % 2 else 0
        for x in range(-90 + off, W + 90, 90):
            ctx.move_to(x, y); ctx.line_to(x, min(y + 90, 1360))
    ctx.stroke()
    # wreath
    wx, wy = 945, 560
    ctx.set_line_width(26); ctx.set_source_rgb(*hexc('2f7a4a')); ctx.new_path(); ctx.arc(wx, wy, 58, 0, 2*math.pi); ctx.stroke()
    ctx.set_line_width(10); ctx.set_source_rgb(*hexc('3f9a5e'))
    for k in range(12):
        an = k/12*2*math.pi
        ctx.new_path(); ctx.arc(wx+58*math.cos(an), wy+58*math.sin(an), 12, an, an+2.5); ctx.stroke()
    for k in range(6):
        an = k/6*2*math.pi + 0.3
        ctx.new_path(); ctx.arc(wx+58*math.cos(an), wy+58*math.sin(an), 8, 0, 2*math.pi); ctx.set_source_rgb(*RED); ctx.fill()
    ctx.move_to(wx-22, wy+60); ctx.line_to(wx-34, wy+100); ctx.line_to(wx, wy+66); ctx.line_to(wx+34, wy+100); ctx.line_to(wx+22, wy+60); ctx.close_path()
    ctx.set_source_rgb(*RED); ctx.fill()
    # string of lights
    ctx.set_source_rgb(*hexc('2b5a3a')); ctx.set_line_width(5)
    ctx.move_to(-20, 40)
    for i in range(6):
        x0 = -20 + i * 190
        ctx.curve_to(x0 + 60, 110, x0 + 130, 110, x0 + 190, 40)
    ctx.stroke()
    cols = [hexc('ff4d4d'), hexc('ffd23f'), hexc('3ddc84'), hexc('4dabff')]
    for i in range(30):
        u = i / 29
        x = -20 + u * 1140
        seg = (x + 20) % 190 / 190
        y = 40 + 70 * 4 * seg * (1 - seg) * 0.75 + 10
        on = 0.55 + 0.45 * math.sin(t * 4 + i * 1.7)
        c = cols[i % 4]
        ctx.set_source_rgba(*c, 0.25 * on); ctx.arc(x, y + 14, 26, 0, 2 * math.pi); ctx.fill()
        ellipse(ctx, x, y + 14, 11, 16); ctx.set_source_rgb(*mix(c, (1, 1, 1), 0.3 * on)); ctx.fill()
    # counter
    ctx.set_source_rgb(*hexc('b5763f')); ctx.rectangle(0, 1340, W, 40); ctx.fill()
    g = cairo.LinearGradient(0, 1380, 0, H)
    g.add_color_stop_rgb(0, *hexc('9a5f30')); g.add_color_stop_rgb(1, *hexc('6e401f'))
    ctx.set_source(g); ctx.rectangle(0, 1380, W, H - 1380); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(4)
    for y in (1470, 1580, 1700, 1820):
        ctx.move_to(0, y); ctx.line_to(W, y + 8)
    ctx.stroke()

# ---------------------------------------------------------------- characters
def eye(ctx, x, y, s, blink, look=(0, 0), big=False):
    r = (22 if big else 17) * s
    h = r * (1 - 0.9 * blink)
    ellipse(ctx, x, y, r * 0.8, h); ctx.set_source_rgb(*INK); ctx.fill()
    if blink < 0.5:
        ctx.set_source_rgb(1, 1, 1)
        ctx.arc(x - r * 0.25 + look[0] * 4, y - r * 0.35 + look[1] * 4, r * 0.3, 0, 2 * math.pi); ctx.fill()

def blink_at(t, seed):
    p = (t + seed) % 3.3
    return clamp(1 - abs(p - 0.1) / 0.08) if p < 0.2 else 0

def mouth(ctx, x, y, s, mood, talk):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(6 * s); ctx.set_source_rgb(*INK)
    if mood in ('shock', 'scared'):
        o = 1 + 0.25 * talk
        ellipse(ctx, x, y + 6 * s, 16 * s * o, 22 * s * o); ctx.set_source_rgb(*hexc('7a2a20')); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.stroke()
    elif talk > 0.05:
        ctx.move_to(x - 26 * s, y)
        ctx.curve_to(x - 20 * s, y + 40 * s * talk + 6 * s, x + 20 * s, y + 40 * s * talk + 6 * s, x + 26 * s, y)
        ctx.close_path(); ctx.set_source_rgb(*hexc('7a2a20')); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.stroke()
    elif mood == 'smug':
        ctx.move_to(x - 22 * s, y + 4 * s); ctx.curve_to(x - 5 * s, y + 14 * s, x + 15 * s, y + 8 * s, x + 26 * s, y - 8 * s); ctx.stroke()
    else:
        ctx.arc(x, y - 8 * s, 26 * s, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()

def talk_amt(t, active):
    if not active: return 0
    return 0.5 + 0.5 * math.sin(t * 22) * abs(math.sin(t * 7.3))

def draw_egg(ctx, x, yf, t, mood='happy', talk=False, cover_eyes=False, sweat=False,
             sugar=0.0, fan=False, jump=0.0):
    s = 1.0
    bob = math.sin(t * 3.2) * 6 + (-math.sin(t * 40) * 5 if mood == 'scared' else 0)
    yf = yf - jump
    cy = yf - 150 + bob
    tk = talk_amt(t, talk)
    # shadow
    ellipse(ctx, x, yf + 6, 95, 16); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    # feet
    for dx in (-38, 38):
        ellipse(ctx, x + dx, yf - 4, 30, 14); fill_stroke(ctx, hexc('f39a2b'), 5)
    # arms behind body?
    def body_path():
        ctx.new_path()
        ctx.move_to(x, cy - 135)
        ctx.curve_to(x + 85, cy - 135, x + 112, cy - 10, x + 108, cy + 40)
        ctx.curve_to(x + 104, cy + 120, x + 50, cy + 140, x, cy + 140)
        ctx.curve_to(x - 50, cy + 140, x - 104, cy + 120, x - 108, cy + 40)
        ctx.curve_to(x - 112, cy - 10, x - 85, cy - 135, x, cy - 135)
        ctx.close_path()
    body_path()
    g = cairo.RadialGradient(x - 30, cy - 50, 10, x, cy, 160)
    g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *hexc('f3e6cf'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgb(*INK); ctx.stroke()
    # sugar dots on body
    if sugar > 0:
        rnd = random.Random(7)
        for i in range(int(90 * sugar)):
            a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(0, 1) ** 0.5
            px = x + math.cos(a) * 90 * r; py = cy + math.sin(a) * 120 * r
            ctx.set_source_rgb(*(hexc('ffffff') if i % 3 else hexc('8a5a2b')))
            ctx.arc(px, py, 4, 0, 2 * math.pi); ctx.fill()
    # chef hat
    hx, hy = x + 6, cy - 128
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-0.12)
    rrect(ctx, -48, -30, 96, 40, 10); fill_stroke(ctx, (1, 1, 1), 6)
    ctx.new_path()
    ctx.arc(-30, -50, 32, 0, 2 * math.pi); ctx.new_sub_path(); ctx.arc(0, -70, 38, 0, 2 * math.pi)
    ctx.new_sub_path(); ctx.arc(30, -50, 32, 0, 2 * math.pi)
    fill_stroke(ctx, (1, 1, 1), 6)
    ctx.rectangle(-44, -34, 88, 26); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()
    # cheeks
    for dx in (-60, 60):
        ellipse(ctx, x + dx, cy + 30, 18, 11); ctx.set_source_rgba(*hexc('ff8a7a'), 0.55); ctx.fill()
    b = blink_at(t, 0.0)
    big = mood in ('shock', 'scared')
    eye(ctx, x - 34, cy - 10, s, b, big=big); eye(ctx, x + 34, cy - 10, s, b, big=big)
    if mood in ('shock', 'scared'):
        ctx.set_line_width(5); ctx.set_source_rgb(*INK)
        ctx.move_to(x - 56, cy - 48); ctx.line_to(x - 18, cy - 40)
        ctx.move_to(x + 56, cy - 48); ctx.line_to(x + 18, cy - 40); ctx.stroke()
    mouth(ctx, x, cy + 42, s, mood, tk)
    # arms
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*INK); ctx.set_line_width(9)
    if cover_eyes:
        for side in (-1, 1):
            ctx.move_to(x + side * 100, cy + 50)
            ctx.curve_to(x + side * 140, cy + 10, x + side * 90, cy - 40, x + side * 40, cy - 12)
            ctx.stroke()
            ellipse(ctx, x + side * 36, cy - 12, 28, 24); fill_stroke(ctx, (1, 1, 1), 6)
    elif fan:
        a = math.sin(t * 18) * 0.5
        ctx.move_to(x - 100, cy + 50); ctx.line_to(x - 150, cy + 60); ctx.stroke()
        ellipse(ctx, x - 156, cy + 62, 16, 14); fill_stroke(ctx, (1, 1, 1), 5)
        ctx.move_to(x + 100, cy + 40); ctx.line_to(x + 150 + 10 * a, cy - 30); ctx.stroke()
        ctx.save(); ctx.translate(x + 160 + 10 * a, cy - 45); ctx.rotate(a)
        ctx.move_to(0, 0); ctx.arc(0, 0, 60, -2.2, -0.9); ctx.close_path()
        fill_stroke(ctx, hexc('4dabff'), 5); ctx.restore()
    else:
        wave = math.sin(t * 6) * 0.4 if mood in ('happy',) and talk else 0
        ctx.move_to(x - 100, cy + 50); ctx.line_to(x - 150, cy + 80); ctx.stroke()
        ellipse(ctx, x - 156, cy + 84, 16, 14); fill_stroke(ctx, (1, 1, 1), 5)
        ex, ey = x + 150 + 20 * math.cos(wave + 1.2), cy - 10 + 30 * math.sin(wave - 0.6)
        ctx.set_source_rgb(*INK); ctx.set_line_width(9)
        ctx.move_to(x + 100, cy + 40); ctx.line_to(ex, ey); ctx.stroke()
        ellipse(ctx, ex + 4, ey - 4, 16, 14); fill_stroke(ctx, (1, 1, 1), 5)
    if sweat:
        for i, (dx, dy) in enumerate([(-95, -70), (100, -90)]):
            ph = (t * 1.4 + i * 0.5) % 1
            sx, sy = x + dx, cy + dy + ph * 50
            ctx.set_source_rgba(*hexc('5ab8ff'), 1 - ph)
            ctx.move_to(sx, sy - 22); ctx.curve_to(sx + 14, sy - 2, sx + 12, sy + 10, sx, sy + 10)
            ctx.curve_to(sx - 12, sy + 10, sx - 14, sy - 2, sx, sy - 22); ctx.fill()

def draw_pot(ctx, x, yf, t, mood='happy', talk=False, point=False, jump=0.0):
    bob = math.sin(t * 2.6 + 1) * 5
    yf = yf - jump
    top = yf - 250 + bob
    tk = talk_amt(t, talk)
    ellipse(ctx, x, yf + 6, 150, 18); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    # legs
    for dx in (-60, 60):
        ellipse(ctx, x + dx, yf - 6, 36, 14); fill_stroke(ctx, hexc('3b2418'), 4, hexc('2a1810'))
    # handles
    for side in (-1, 1):
        rrect(ctx, x + side * 150 - (40 if side < 0 else 0), top + 70, 40, 34, 14)
        fill_stroke(ctx, hexc('2f2f36'), 6)
    # body
    rrect(ctx, x - 140, top + 30, 280, 210, 46)
    g = cairo.LinearGradient(x - 140, 0, x + 140, 0)
    g.add_color_stop_rgb(0, *hexc('e6493f')); g.add_color_stop_rgb(1, *hexc('b82d27'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.35); rrect(ctx, x - 118, top + 52, 26, 120, 13); ctx.fill()
    # rim
    rrect(ctx, x - 158, top + 14, 316, 34, 17); fill_stroke(ctx, hexc('c9c9d1'), 6)
    # santa hat
    ctx.save(); ctx.translate(x + 10, top + 14); ctx.rotate(0.08)
    ctx.move_to(-120, 0); ctx.curve_to(-90, -120, 40, -170, 150, -110)
    ctx.curve_to(110, -80, 90, -40, 120, 0); ctx.close_path()
    fill_stroke(ctx, RED, 6)
    sw = math.sin(t * 3) * 6
    ctx.new_path(); ctx.arc(158 + sw, -104, 26, 0, 2 * math.pi); fill_stroke(ctx, (1, 1, 1), 6)
    rrect(ctx, -136, -26, 272, 40, 20); fill_stroke(ctx, (1, 1, 1), 6)
    ctx.restore()
    # face
    cy = top + 130
    b = blink_at(t, 1.3)
    eye(ctx, x - 50, cy, 1.05, b); eye(ctx, x + 50, cy, 1.05, b)
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1, 1):  # lashes
        ex = x + side * 50
        for k in (-1, 0, 1):
            ctx.move_to(ex + side * 12 + k * 6, cy - 14); ctx.line_to(ex + side * 22 + k * 9, cy - 30)
        ctx.stroke()
    if mood == 'smug':  # half-lid eyelids
        for side in (-1, 1):
            ctx.rectangle(x + side * 50 - 18, cy - 22, 36, 14); ctx.set_source_rgb(*hexc('cf3a33')); ctx.fill()
            ctx.move_to(x + side * 50 - 18, cy - 8); ctx.line_to(x + side * 50 + 18, cy - 8)
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for dx in (-88, 88):
        ellipse(ctx, x + dx, cy + 36, 20, 12); ctx.set_source_rgba(*hexc('ff9a8a'), 0.6); ctx.fill()
    mouth(ctx, x, cy + 52, 1.1, mood, tk)
    # arms
    ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x + 150, top + 160); ctx.line_to(x + 190, top + 220); ctx.stroke()
    ellipse(ctx, x + 194, top + 226, 18, 16); fill_stroke(ctx, hexc('ffd84d'), 5)
    if point:
        ctx.set_source_rgb(*INK); ctx.set_line_width(9)
        ctx.move_to(x - 150, top + 150); ctx.line_to(x - 220, top + 110 + 8 * math.sin(t * 8)); ctx.stroke()
        ellipse(ctx, x - 226, top + 106 + 8 * math.sin(t * 8), 18, 16); fill_stroke(ctx, hexc('ffd84d'), 5)
    else:
        ctx.move_to(x - 150, top + 160); ctx.line_to(x - 190, top + 220); ctx.stroke()
        ellipse(ctx, x - 194, top + 226, 18, 16); fill_stroke(ctx, hexc('ffd84d'), 5)

# ---------------------------------------------------------------- UI bits
def bubble(ctx, cx, cy, text, p, tail_x, tail_y, size=44, maxw=560, color=(1, 1, 1)):
    if p <= 0: return
    sc = back_out(clamp(p / 0.25)) if p < 0.25 else 1
    font(ctx, size)
    lines = wrap(ctx, text, maxw)
    lh = size * 1.22
    w = max(ctx.text_extents(l).x_advance for l in lines) + 70
    h = lh * len(lines) + 46
    ctx.save(); ctx.translate(tail_x, tail_y); ctx.scale(sc, sc); ctx.translate(-tail_x, -tail_y)
    x0, y0 = cx - w / 2, cy - h / 2
    # tail
    bx = clamp(tail_x, x0 + 60, x0 + w - 60)
    by = y0 + h if tail_y > cy else y0
    ctx.move_to(bx - 26, by); ctx.line_to(tail_x, tail_y); ctx.line_to(bx + 26, by); ctx.close_path()
    fill_stroke(ctx, color, 6)
    rrect(ctx, x0, y0, w, h, 34); fill_stroke(ctx, color, 6)
    ctx.move_to(bx - 22, by); ctx.line_to(bx + 22, by)
    ctx.set_line_width(10); ctx.set_source_rgb(*color); ctx.stroke()
    for i, l in enumerate(lines):
        text_c(ctx, l, cx, y0 + 23 + size * 0.95 + i * lh, size)
    ctx.restore()

def header(ctx, t, step, text, title=False):
    p = ease_out(t / 0.45)
    yoff = (1 - p) * -260
    ctx.save(); ctx.translate(0, yoff)
    # card
    font(ctx, 58)
    lines = wrap(ctx, text, 860)
    h = 120 + 70 * len(lines)
    rrect(ctx, 70, 190, W - 140, h, 40)
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.save(); ctx.translate(0, 12); ctx.fill_preserve(); ctx.restore()
    ctx.new_path(); rrect(ctx, 70, 190, W - 140, h, 40); fill_stroke(ctx, (1, 1, 1), 7)
    # pill
    font(ctx, 40)
    pw = ctx.text_extents(step).x_advance + 70
    rrect(ctx, W / 2 - pw / 2, 160, pw, 70, 35); fill_stroke(ctx, GREEN if not title else RED, 6)
    text_c(ctx, step, W / 2, 210, 40, (1, 1, 1))
    for i, l in enumerate(lines):
        text_c(ctx, l, W / 2, 300 + i * 70, 58)
    ctx.restore()

# ---------------------------------------------------------------- props
def bread_roll(ctx, x, y, s=1.0, rot=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 120, 62)
    g = cairo.LinearGradient(0, -60, 0, 60)
    g.add_color_stop_rgb(0, *hexc('e7a855')); g.add_color_stop_rgb(1, *hexc('b9772f'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.set_line_width(6); ctx.set_source_rgb(*hexc('f6d79a'))
    ctx.move_to(-70, -10); ctx.curve_to(-20, -40, 30, -40, 75, -12); ctx.stroke()
    ctx.restore()

def slice_(ctx, x, y, s=1.0, rot=0, fried=0.0, wet=0.0, sugar=0.0, seed=1):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 62, 50)
    crumb = mix(CRUMB, hexc('f0d79c'), wet)
    crumb = mix(crumb, FRIED, fried)
    ctx.set_source_rgb(*mix(CRUST, hexc('8c4f1c'), fried)); ctx.fill_preserve()
    ctx.set_line_width(6); ctx.set_source_rgb(*INK); ctx.stroke()
    ellipse(ctx, 0, 2, 48, 37); ctx.set_source_rgb(*crumb); ctx.fill()
    rnd = random.Random(seed)
    ctx.set_source_rgba(*mix(hexc('d9b97a'), hexc('a0601f'), fried), 0.8)
    for _ in range(9):
        ctx.arc(rnd.uniform(-34, 34), rnd.uniform(-22, 26), rnd.uniform(3, 6), 0, 2 * math.pi); ctx.fill()
    if sugar > 0:
        for i in range(int(40 * sugar)):
            ctx.set_source_rgb(*(hexc('fffaf0') if i % 3 else hexc('7a4a20')))
            ctx.arc(rnd.uniform(-50, 50), rnd.uniform(-38, 40), 3.5, 0, 2 * math.pi); ctx.fill()
    ctx.restore()

def bowl(ctx, x, y, liquid, w=240):
    ellipse(ctx, x, y, w, 46); fill_stroke(ctx, liquid, 6)
    ctx.move_to(x - w, y)
    ctx.curve_to(x - w + 10, y + 190, x + w - 10, y + 190, x + w, y)
    ctx.curve_to(x + w * 0.6, y + 40, x - w * 0.6, y + 40, x - w, y)
    ctx.close_path(); fill_stroke(ctx, hexc('4f86c6'), 6)
    ctx.set_source_rgba(1, 1, 1, 0.3); ellipse(ctx, x - w * 0.55, y + 70, 22, 40); ctx.fill()

def knife(ctx, x, y, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.move_to(0, 0); ctx.line_to(0, 190); ctx.curve_to(40, 150, 50, 60, 46, 0); ctx.close_path()
    fill_stroke(ctx, hexc('dfe3ea'), 6)
    rrect(ctx, -6, -120, 58, 128, 16); fill_stroke(ctx, hexc('5b3a22'), 6)
    ctx.restore()

def pan(ctx, x, y, t, sizzle=True):
    rrect(ctx, x + 250, y - 22, 300, 44, 22); fill_stroke(ctx, hexc('2f2f36'), 6)
    ellipse(ctx, x, y + 14, 290, 74); fill_stroke(ctx, hexc('2f2f36'), 6)
    ellipse(ctx, x, y, 260, 58); ctx.set_source_rgb(*hexc('d8b13c')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(4)
    for i in range(3):
        ellipse(ctx, x - 60 + i * 70 + 20 * math.sin(t * 3 + i), y - 8, 40, 8); ctx.stroke()

def steam(ctx, x, y, t, n=3, alpha=0.5):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(12)
    for i in range(n):
        ph = (t * 0.7 + i / n) % 1
        a = alpha * math.sin(ph * math.pi)
        ctx.set_source_rgba(1, 1, 1, a)
        xx = x + (i - (n - 1) / 2) * 110
        yy = y - ph * 200
        ctx.move_to(xx, yy)
        ctx.curve_to(xx + 30, yy - 40, xx - 30, yy - 80, xx, yy - 120); ctx.stroke()

def sparkle(ctx, x, y, r, a=1.0, col=(1, 0.9, 0.4)):
    ctx.set_source_rgba(*col, a)
    ctx.move_to(x, y - r); ctx.curve_to(x, y, x, y, x + r, y); ctx.curve_to(x, y, x, y, x, y + r)
    ctx.curve_to(x, y, x, y, x - r, y); ctx.curve_to(x, y, x, y, x, y - r); ctx.fill()

def props_on(ctx):
    ctx.save(); ctx.translate(540, 880); ctx.scale(1.25, 1.25); ctx.translate(-540, -780)


# ================================================================ NEW CAST (ingredients)
import json
TIM = json.load(open(os.environ.get("TIMING", "timing.json"))) if os.path.exists(os.environ.get("TIMING", "timing.json")) else {}

PINK = hexc('ff7fb6'); PINK2 = hexc('ffb3d4'); CIN = hexc('9a5326'); CIN2 = hexc('c47a3c')
BLUE = hexc('2f6fb5'); TEAR = hexc('6cc6ff')

def star(ctx, x, y, r, col=(1, 0.85, 0.2)):
    ctx.new_path()
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        (ctx.move_to if k == 0 else ctx.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
    ctx.close_path(); fill_stroke(ctx, col, 3)

def spiral_eye(ctx, x, y, r, t, d=1):
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.new_path()
    for k in range(60):
        a = k / 60 * 4 * math.pi * d + t * 8; rr = r * k / 60
        (ctx.move_to if k == 0 else ctx.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
    ctx.stroke()

def squeeze_eye(ctx, x, y, side):
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x - 14 * side, y - 12); ctx.line_to(x + 10 * side, y); ctx.line_to(x - 14 * side, y + 12); ctx.stroke()

# ---------------------------------------------------------------- OVINHO (ovo medroso)
def draw_ovinho(ctx, x, yf, t, mood='happy', talk=False, rot=0.0, cover_eyes=False, sweat=False,
                fan=False, sugar=0.0, jump=0.0, crack=0.15, hat=0.0, shake=0.0, wave_arm=False):
    tk = talk_amt(t, talk)
    ellipse(ctx, x, yf + 6, 95 * (1 - min(jump, 300) / 600), 16); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    ctx.save()
    ctx.translate(x + shake * math.sin(t * 70) * 10, yf - jump); ctx.rotate(rot)
    bob = math.sin(t * 3.2) * 6 + (-abs(math.sin(t * 40)) * 6 if mood in ('scared', 'shock') else 0)
    cy = -150 + bob
    for dx in (-38, 38):   # feet (big clown shoes)
        ellipse(ctx, dx + 8 * (1 if dx > 0 else -1), -4, 36, 15); fill_stroke(ctx, hexc('f39a2b'), 5)
    def body():
        ctx.new_path(); ctx.move_to(0, cy - 140)
        ctx.curve_to(80, cy - 140, 112, cy - 10, 108, cy + 40)
        ctx.curve_to(104, cy + 120, 50, cy + 140, 0, cy + 140)
        ctx.curve_to(-50, cy + 140, -104, cy + 120, -108, cy + 40)
        ctx.curve_to(-112, cy - 10, -80, cy - 140, 0, cy - 140); ctx.close_path()
    body()
    g = cairo.RadialGradient(-30, cy - 50, 10, 0, cy, 165)
    g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *hexc('f1e2c6'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgb(*INK); ctx.stroke()
    # eggshell crack (gets bigger when he panics / faints)
    if crack > 0:
        ctx.save(); body(); ctx.clip()
        w = 30 + 70 * crack
        pts = [(-w, cy - 92), (-w * 0.6, cy - 112), (-w * 0.2, cy - 90), (w * 0.2, cy - 114), (w * 0.6, cy - 92), (w, cy - 110)]
        if crack > 0.55:   # yolk peeking out of the crack
            ctx.new_path(); ctx.move_to(*pts[0])
            for p in pts[1:]: ctx.line_to(*p)
            ctx.line_to(w, cy - 140); ctx.line_to(-w, cy - 140); ctx.close_path()
            ctx.set_source_rgb(*hexc('ffc21a')); ctx.fill()
            drip = 30 * clamp((crack - 0.55) / 0.45)
            ellipse(ctx, w * 0.3, cy - 95 + drip, 9, 12 + drip * 0.3); ctx.set_source_rgb(*hexc('ffc21a')); ctx.fill()
        ctx.new_path(); ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.set_line_width(5); ctx.set_source_rgb(*INK); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
        ctx.restore()
    if sugar > 0:   # covered in cinnamon sugar = "ovo de Páscoa"
        rnd = random.Random(7)
        for i in range(int(140 * sugar)):
            a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(0, 1) ** 0.5
            ctx.set_source_rgb(*[hexc('ffffff'), hexc('8a4a1b'), hexc('ff7fb6'), hexc('7fd3ff'), hexc('ffd84d')][i % 5])
            ctx.arc(math.cos(a) * 92 * r, cy + 10 + math.sin(a) * 120 * r, 4.5, 0, 2 * math.pi); ctx.fill()
    # chef hat (can fly off)
    ctx.save(); ctx.translate(6 + hat * 60, cy - 132 - hat * 340); ctx.rotate(-0.12 + hat * 5)
    rrect(ctx, -46, -30, 92, 40, 10); fill_stroke(ctx, (1, 1, 1), 6)
    ctx.new_path(); ctx.arc(-30, -50, 30, 0, 2 * math.pi); ctx.new_sub_path(); ctx.arc(0, -70, 36, 0, 2 * math.pi)
    ctx.new_sub_path(); ctx.arc(30, -50, 30, 0, 2 * math.pi); fill_stroke(ctx, (1, 1, 1), 6)
    ctx.rectangle(-42, -34, 84, 26); ctx.set_source_rgb(1, 1, 1); ctx.fill(); ctx.restore()
    for dx in (-62, 62):
        ellipse(ctx, dx, cy + 32, 19, 11); ctx.set_source_rgba(*hexc('ff8a7a'), 0.6); ctx.fill()
    b = blink_at(t, 0.0)
    ey = cy - 8
    if mood == 'dizzy':
        spiral_eye(ctx, -36, ey, 22, t, 1); spiral_eye(ctx, 36, ey, 22, t, -1)
    elif mood in ('sneeze', 'closed'):
        squeeze_eye(ctx, -36, ey, 1); squeeze_eye(ctx, 36, ey, -1)
    else:
        big = mood in ('shock', 'scared')
        if big:   # huge bulging eyes
            for s in (-1, 1):
                ellipse(ctx, s * 38, ey, 30, 36); fill_stroke(ctx, (1, 1, 1), 5)
                ctx.arc(s * 38 + 4 * math.sin(t * 30), ey + 4, 11, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        else:
            eye(ctx, -34, ey, 1.1, b); eye(ctx, 34, ey, 1.1, b)
    ctx.set_line_width(6); ctx.set_source_rgb(*INK); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    lift = 22 if mood in ('shock', 'scared') else (6 if mood == 'happy' else 0)
    for s in (-1, 1):   # eyebrows
        ctx.move_to(s * 58, ey - 40 - lift + (8 if mood == 'scared' else 0)); ctx.line_to(s * 18, ey - 44 - lift * 0.6); ctx.stroke()
    mm = 'shock' if mood in ('shock', 'scared') else ('shock' if mood == 'sneeze' else mood)
    if mood == 'dizzy':
        ctx.move_to(-24, cy + 44)
        for k in range(1, 7): ctx.line_to(-24 + k * 8, cy + 44 + (6 if k % 2 else -6))
        ctx.stroke()
        if talk: ellipse(ctx, 0, cy + 50, 12, 10 + 10 * tk); ctx.set_source_rgb(*hexc('7a2a20')); ctx.fill()
    else:
        mouth(ctx, 0, cy + 44, 1.05, mm, tk)
        if mood == 'happy' and tk < 0.05:   # buck tooth
            rrect(ctx, -9, cy + 38, 18, 16, 4); fill_stroke(ctx, (1, 1, 1), 3)
    # arms
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*INK); ctx.set_line_width(9)
    if cover_eyes:
        for s in (-1, 1):
            ctx.move_to(s * 100, cy + 50); ctx.curve_to(s * 140, cy + 10, s * 90, cy - 40, s * 40, cy - 12); ctx.stroke()
            ellipse(ctx, s * 36, cy - 12, 30, 26); fill_stroke(ctx, (1, 1, 1), 6)
    elif fan:
        a = math.sin(t * 22) * 0.6
        ctx.move_to(-100, cy + 50); ctx.line_to(-150, cy + 60); ctx.stroke()
        ellipse(ctx, -156, cy + 62, 16, 14); fill_stroke(ctx, (1, 1, 1), 5)
        ctx.set_source_rgb(*INK); ctx.set_line_width(9)
        ctx.move_to(100, cy + 40); ctx.line_to(150 + 10 * a, cy - 30); ctx.stroke()
        ctx.save(); ctx.translate(160 + 10 * a, cy - 45); ctx.rotate(a)
        ctx.move_to(0, 0); ctx.arc(0, 0, 64, -2.2, -0.9); ctx.close_path(); fill_stroke(ctx, hexc('4dabff'), 5); ctx.restore()
    else:
        up = mood in ('shock', 'scared') or wave_arm
        for s in (-1, 1):
            wv = math.sin(t * 14 + s) * 0.5 if up else 0
            hx, hy = s * (150 + 20 * math.cos(wv)), (cy - 90 + 30 * math.sin(wv)) if up else cy + 80
            ctx.set_source_rgb(*INK); ctx.set_line_width(9)
            ctx.move_to(s * 100, cy + 45); ctx.line_to(hx, hy); ctx.stroke()
            ellipse(ctx, hx, hy, 17, 15); fill_stroke(ctx, (1, 1, 1), 5)
    if sweat:
        for i, (dx, dy) in enumerate([(-100, -70), (104, -90), (-80, -110)]):
            ph = (t * 1.6 + i * 0.37) % 1; sx, sy = dx, cy + dy + ph * 60
            ctx.set_source_rgba(*hexc('5ab8ff'), 1 - ph)
            ctx.move_to(sx, sy - 22); ctx.curve_to(sx + 14, sy - 2, sx + 12, sy + 10, sx, sy + 10)
            ctx.curve_to(sx - 12, sy + 10, sx - 14, sy - 2, sx, sy - 22); ctx.fill()
    if mood == 'dizzy':   # stars orbiting his head
        for k in range(3):
            a = t * 4 + k * 2.09
            star(ctx, 95 * math.cos(a), cy - 150 + 22 * math.sin(a), 18)
    ctx.restore()

# ---------------------------------------------------------------- DONA CANELA (pau de canela diva)
def draw_canela(ctx, x, yf, t, mood='diva', talk=False, pose='hip', spin=0.0, jump=0.0, shake=0.0, spot=False):
    tk = talk_amt(t, talk)
    if spot:   # spotlight
        g = cairo.RadialGradient(x, yf - 200, 40, x, yf - 200, 380)
        g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.55); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        ctx.set_source(g); ctx.arc(x, yf - 200, 380, 0, 2 * math.pi); ctx.fill()
    ellipse(ctx, x, yf + 6, 80, 14); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
    ctx.save(); ctx.translate(x, yf - jump)
    ctx.rotate(shake * 0.12 * math.sin(t * 34))
    sx = math.cos(spin * 2 * math.pi * 3) if spin > 0 else 1
    ctx.scale(sx if abs(sx) > 0.08 else 0.08, 1)
    sway = math.sin(t * 2.4) * 0.03; ctx.rotate(sway)
    top = -390 + math.sin(t * 3) * 5
    # legs + red heels
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*INK); ctx.set_line_width(8)
    for s in (-1, 1):
        ctx.move_to(s * 24, -40); ctx.line_to(s * 30, -12); ctx.stroke()
        ctx.move_to(s * 30 - 14, -2); ctx.line_to(s * 30 + 22 * s, -2); ctx.line_to(s * 30 + 18 * s, -18); ctx.close_path()
        fill_stroke(ctx, RED, 4); ctx.set_source_rgb(*INK); ctx.set_line_width(8)
    # body: rolled cinnamon bark
    rrect(ctx, -62, top, 124, -40 - top, 36)
    g = cairo.LinearGradient(-62, 0, 62, 0)
    g.add_color_stop_rgb(0, *hexc('7a3f1b')); g.add_color_stop_rgb(0.45, *CIN2); g.add_color_stop_rgb(1, *hexc('6d3615'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.set_line_width(4)
    for i, bx in enumerate((-34, -8, 22, 44)):
        ctx.set_source_rgba(*(hexc('5a2a0e') if i % 2 else hexc('e09a5a')), 0.55)
        ctx.move_to(bx, top + 40); ctx.curve_to(bx + 6, top + 140, bx - 6, top + 240, bx + 2, -60); ctx.stroke()
    # rolled top with spiral
    ellipse(ctx, 0, top + 6, 60, 24); fill_stroke(ctx, hexc('d9925a'), 6)
    ctx.set_source_rgb(*hexc('7a3f1b')); ctx.set_line_width(4); ctx.new_path()
    for k in range(50):
        a = k / 50 * 5 * math.pi; r = 44 * (1 - k / 50)
        (ctx.move_to if k == 0 else ctx.line_to)(r * math.cos(a), top + 6 + r * 0.4 * math.sin(a))
    ctx.stroke()
    # diva tiara on top of the roll
    ctx.new_path(); ctx.move_to(-44, top - 6)
    for k, (px, py) in enumerate([(-34, -44), (-20, -18), (0, -62), (20, -18), (34, -44), (44, -6)]):
        ctx.line_to(px, top + py)
    ctx.close_path(); fill_stroke(ctx, GOLD, 4)
    for px, py, c in [(0, -50, hexc('ff4d8d')), (-32, -34, hexc('4dd2ff')), (32, -34, hexc('4dd2ff'))]:
        ctx.arc(px, top + py, 7, 0, 2 * math.pi); fill_stroke(ctx, c, 3)
    fy = top + 130
    # eyes: eyeshadow, long lashes
    b = blink_at(t, 0.7)
    for s in (-1, 1):
        ex = s * 27
        ctx.set_source_rgba(*hexc('7b5cff'), 0.55); ellipse(ctx, ex, fy - 12, 22, 14); ctx.fill()
        if mood == 'laugh':
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.new_path(); ctx.arc(ex, fy + 4, 14, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
        else:
            h = 17 * (1 - 0.9 * b)
            ellipse(ctx, ex, fy, 13, h); ctx.set_source_rgb(*INK); ctx.fill()
            if b < 0.5:
                ctx.set_source_rgb(1, 1, 1); ctx.arc(ex - 4, fy - 6, 4.5, 0, 2 * math.pi); ctx.fill()
            if mood in ('diva', 'smug'):   # heavy half-lid = side-eye
                ctx.rectangle(ex - 15, fy - 20, 30, 15); ctx.set_source_rgb(*hexc('a85f2c')); ctx.fill()
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.move_to(ex - 15, fy - 5); ctx.line_to(ex + 15, fy - 5); ctx.stroke()
        ctx.set_source_rgb(*INK); ctx.set_line_width(4)
        for k in range(3):
            lx = ex + s * (6 + k * 6)
            ctx.move_to(lx, fy - 12); ctx.line_to(lx + s * (8 + k * 3), fy - 30 + k * 4); ctx.stroke()
        ctx.new_path(); ctx.set_line_width(5)
        ctx.move_to(ex - 14, fy - 36 - (8 if mood == 'shout' else 0) + (6 if s > 0 and mood == 'smug' else 0))
        ctx.line_to(ex + 14, fy - 40 - (8 if mood == 'shout' else 0)); ctx.stroke()
    for s in (-1, 1):
        ellipse(ctx, s * 44, fy + 28, 13, 8); ctx.set_source_rgba(*hexc('ff6f91'), 0.7); ctx.fill()
        ctx.arc(s * 64, fy + 26, 9, 0, 2 * math.pi); fill_stroke(ctx, GOLD, 3)   # earrings
    # lips
    my = fy + 52
    if tk > 0.05 or mood in ('laugh', 'shout'):
        o = max(tk, 0.7 if mood in ('laugh', 'shout') else 0)
        ctx.new_path(); ctx.move_to(-24, my); ctx.curve_to(-18, my + 30 * o + 8, 18, my + 30 * o + 8, 24, my)
        ctx.curve_to(10, my - 8, -10, my - 8, -24, my); ctx.close_path()
        ctx.set_source_rgb(*hexc('7a1a2a')); ctx.fill_preserve(); ctx.set_source_rgb(*hexc('e01e48')); ctx.set_line_width(7); ctx.stroke()
    else:
        ctx.new_path(); ctx.move_to(-22, my); ctx.curve_to(-10, my - 10, -4, my - 2, 0, my - 6)
        ctx.curve_to(4, my - 2, 10, my - 10, 22, my); ctx.curve_to(10, my + 14, -10, my + 14, -22, my); ctx.close_path()
        fill_stroke(ctx, hexc('e01e48'), 3)
    # pink feather boa
    by = top + 215
    for k in range(17):
        u = k / 16; bx = -100 + 200 * u
        yy = by + 18 * math.sin(u * math.pi) + 4 * math.sin(t * 6 + k)
        ctx.arc(bx, yy, 20, 0, 2 * math.pi); ctx.set_source_rgb(*(PINK if k % 2 else PINK2)); ctx.fill()
    for s in (-1, 1):
        for k in range(6):
            ctx.arc(s * (100 + 4 * math.sin(t * 5 + k)), by + 20 + k * 22, 17, 0, 2 * math.pi)
            ctx.set_source_rgb(*(PINK if k % 2 else PINK2)); ctx.fill()
    # arms
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ay = top + 235
    def hand(hx, hy):
        ellipse(ctx, hx, hy, 15, 13); fill_stroke(ctx, (1, 1, 1), 4)
        ctx.set_source_rgb(*INK); ctx.set_line_width(8)
    if pose == 'shake':   # both arms up shaking powder
        for s in (-1, 1):
            hx, hy = s * 120 + 8 * math.sin(t * 40), top - 30 + 10 * math.sin(t * 40 + s)
            ctx.move_to(s * 62, ay); ctx.line_to(hx, hy); ctx.stroke(); hand(hx, hy)
    else:
        # left arm
        if pose == 'point':
            hx, hy = -190, ay - 40 + 6 * math.sin(t * 9)
            ctx.move_to(-62, ay); ctx.line_to(hx, hy); ctx.stroke(); hand(hx, hy)
        else:   # hand on hip
            ctx.move_to(-62, ay); ctx.line_to(-110, ay + 50); ctx.line_to(-66, ay + 95); ctx.stroke(); hand(-66, ay + 95)
        # right arm
        if pose in ('hip', 'point'):
            w = math.sin(t * 5) * 0.25
            hx, hy = 120 + 20 * math.sin(w), ay - 120 + 20 * math.cos(w)
            ctx.move_to(62, ay); ctx.line_to(105, ay - 60); ctx.line_to(hx, hy); ctx.stroke(); hand(hx, hy)
        elif pose == 'kiss':
            ctx.move_to(62, ay); ctx.line_to(90, ay - 40); ctx.line_to(30, fy + 52); ctx.stroke(); hand(30, fy + 52)
    ctx.restore()

# ---------------------------------------------------------------- SEU PÃO (pão francês velho)
def mustache(ctx, x, y, s, t, talk):
    wig = math.sin(t * 20) * 4 * (1 if talk else 0)
    for side in (-1, 1):
        ctx.new_path(); ctx.move_to(x, y)
        ctx.curve_to(x + side * 20 * s, y - 14 * s + wig, x + side * 46 * s, y - 10 * s, x + side * 56 * s, y + 4 * s + wig)
        ctx.curve_to(x + side * 66 * s, y + 16 * s, x + side * 58 * s, y - 14 * s, x + side * 66 * s, y - 16 * s)
        ctx.curve_to(x + side * 60 * s, y + 24 * s, x + side * 30 * s, y + 18 * s, x, y + 10 * s)
        ctx.close_path(); fill_stroke(ctx, hexc('fbfbf6'), max(2, 4 * s))

def draw_pao(ctx, x, y, t, s=1.0, mood='sleep', talk=False, rot=0.0):
    tk = talk_amt(t, talk)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if mood == 'shock': ctx.translate(math.sin(t * 60) * 4, 0)
    ellipse(ctx, 0, 0, 160, 80)
    g = cairo.LinearGradient(0, -80, 0, 80)
    g.add_color_stop_rgb(0, *hexc('e9ab58')); g.add_color_stop_rgb(1, *hexc('b2702b'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.set_line_width(7); ctx.set_source_rgb(*hexc('f6d79a'))
    ctx.move_to(-120, -18); ctx.curve_to(-90, -52, -50, -58, -20, -50); ctx.stroke()
    # nightcap
    ctx.save(); ctx.translate(-20, -70); ctx.rotate(-0.15)
    sw = math.sin(t * 2) * 8
    ctx.move_to(-70, 10); ctx.curve_to(-50, -90, 60, -120, 150 + sw, -40)
    ctx.curve_to(80, -60, 40, -20, 60, 14); ctx.close_path(); fill_stroke(ctx, hexc('3d6fd1'), 6)
    ctx.set_line_width(10); ctx.set_source_rgba(1, 1, 1, 0.8)
    for k in range(3):
        ctx.move_to(-30 + k * 40, -40 - k * 22); ctx.line_to(-10 + k * 42, 2 - k * 10); ctx.stroke()
    ctx.new_path(); ctx.arc(152 + sw, -40, 20, 0, 2 * math.pi); fill_stroke(ctx, (1, 1, 1), 5)
    rrect(ctx, -78, -2, 150, 28, 14); fill_stroke(ctx, (1, 1, 1), 5)
    ctx.restore()
    fx, fy = 30, 0
    # eyes
    for side in (-1, 1):
        ex = fx + side * 36
        if mood == 'sleep':
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.new_path(); ctx.arc(ex, fy - 14, 13, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
        elif mood == 'proud':
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.new_path(); ctx.arc(ex, fy - 8, 13, 1.15 * math.pi, 1.85 * math.pi); ctx.stroke()
        elif mood == 'shock':
            ellipse(ctx, ex, fy - 18, 22, 26); fill_stroke(ctx, (1, 1, 1), 5)
            ctx.arc(ex, fy - 16, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        else:   # grumpy squint
            ellipse(ctx, ex, fy - 14, 12, 10); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.rectangle(ex - 14, fy - 28, 28, 12); ctx.set_source_rgb(*hexc('d79a4c')); ctx.fill()
        # bushy white eyebrows
        lift = 18 if mood == 'shock' else 0
        tilt = 10 if mood == 'grumpy' else 0
        ellipse(ctx, ex + side * 4, fy - 40 - lift + side * tilt * -0.5 * -1, 24, 9); fill_stroke(ctx, hexc('fbfbf6'), 3)
    # nose
    ellipse(ctx, fx, fy + 8, 16, 13); fill_stroke(ctx, hexc('d9724a'), 4)
    if tk > 0.05 or mood == 'shock':
        o = max(tk, 0.7 if mood == 'shock' else 0)
        ellipse(ctx, fx, fy + 40, 18, 8 + 18 * o); ctx.set_source_rgb(*hexc('6a2a1a')); ctx.fill()
    mustache(ctx, fx, fy + 24, 1.0, t, talk)
    if mood == 'sleep':
        for k in range(3):
            ph = (t * 0.6 + k / 3) % 1
            ctx.save(); ctx.translate(fx + 110 + ph * 60, fy - 80 - ph * 120)
            text_c(ctx, "Z", 0, 0, 30 + 26 * ph, hexc('3d6fd1'), outline=(1, 1, 1), ow=8)
            ctx.restore()
    ctx.restore()

def slice_face(ctx, x, y, s=1.0, rot=0.0, fried=0.0, wet=0.0, sugar=0.0, seed=1, mood='happy', talk=False,
               t=0.0, shades=0.0, sweat=False, cucumber=False):
    slice_(ctx, x, y, s, rot, fried, wet, sugar, seed)
    tk = talk_amt(t + seed, talk)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for side in (-1, 1):
        ex = side * 17
        if cucumber:
            ctx.arc(ex, -10, 13, 0, 2 * math.pi); fill_stroke(ctx, hexc('8fd16a'), 3)
            ctx.arc(ex, -10, 7, 0, 2 * math.pi); ctx.set_source_rgb(*hexc('d9f5c4')); ctx.fill()
        elif mood == 'shock':
            ellipse(ctx, ex, -10, 10, 12); fill_stroke(ctx, (1, 1, 1), 3)
            ctx.arc(ex, -9, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        elif mood == 'proud':
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.new_path(); ctx.arc(ex, -6, 7, 1.1 * math.pi, 1.9 * math.pi); ctx.stroke()
        else:
            ellipse(ctx, ex, -9, 5, 7); ctx.set_source_rgb(*INK); ctx.fill()
    if shades > 0:
        ctx.save(); ctx.translate(0, -60 * (1 - shades)); ctx.scale(1, 1)
        for side in (-1, 1):
            rrect(ctx, side * 17 - 15, -19, 30, 18, 7); fill_stroke(ctx, hexc('15151f'), 3)
        ctx.set_source_rgb(*hexc('15151f')); ctx.set_line_width(3); ctx.move_to(-3, -12); ctx.line_to(3, -12); ctx.stroke()
        ctx.restore()
    if tk > 0.05 or mood == 'shock':
        ellipse(ctx, 0, 18, 8, 4 + 9 * max(tk, 0.6 if mood == 'shock' else 0)); ctx.set_source_rgb(*hexc('6a2a1a')); ctx.fill()
    mustache(ctx, 0, 8, 0.42, t + seed, talk)
    if sweat:
        ph = (t * 1.8 + seed * 0.3) % 1
        ctx.set_source_rgba(*hexc('5ab8ff'), 1 - ph); ellipse(ctx, 40, -20 + ph * 30, 5, 8); ctx.fill()
    ctx.restore()

# ---------------------------------------------------------------- LEITE CONDENSADO (lata dramática)
def draw_lata(ctx, x, yf, t, s=1.0, mood='cry', talk=False, tilt=0.0, jump=0.0):
    tk = talk_amt(t, talk)
    ctx.save(); ctx.translate(x, yf - jump); ctx.rotate(tilt); ctx.scale(s, s)
    sob = abs(math.sin(t * 9)) * 6 if mood in ('cry', 'joy') else 0
    ctx.translate(0, -sob)
    H, Wd = 220, 92
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*INK); ctx.set_line_width(8)
    for side in (-1, 1):
        ctx.move_to(side * 30, -10); ctx.line_to(side * 36, 6); ctx.stroke()
        ellipse(ctx, side * 42, 8, 20, 9); fill_stroke(ctx, hexc('3a3a46'), 4); ctx.set_source_rgb(*INK); ctx.set_line_width(8)
    ctx.rectangle(-Wd, -H, 2 * Wd, H - 12)
    g = cairo.LinearGradient(-Wd, 0, Wd, 0)
    g.add_color_stop_rgb(0, *hexc('1f4f8f')); g.add_color_stop_rgb(0.4, *hexc('3f86d6')); g.add_color_stop_rgb(1, *hexc('1d4a86'))
    ctx.set_source(g); ctx.fill()
    ellipse(ctx, 0, -12, Wd, 20); ctx.set_source_rgb(*hexc('1d4a86')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-Wd, -H); ctx.line_to(-Wd, -12); ctx.move_to(Wd, -H); ctx.line_to(Wd, -12); ctx.stroke()
    ctx.rectangle(-Wd + 3, -H + 40, 2 * Wd - 6, 140); ctx.set_source_rgb(*hexc('fffaf0')); ctx.fill()
    text_c(ctx, "LEITE", 0, -H + 64, 22, BLUE)
    text_c(ctx, "CONDENSADO", 0, -H + 170, 17, BLUE)
    ellipse(ctx, 0, -H, Wd, 22); fill_stroke(ctx, hexc('d6dbe3'), 6)
    ellipse(ctx, 0, -H, Wd - 16, 14); ctx.set_source_rgb(*hexc('b8bfca')); ctx.set_line_width(3); ctx.stroke()
    fy = -H + 110
    for side in (-1, 1):
        ex = side * 30
        if mood in ('cry', 'joy'):
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.new_path()
            if mood == 'cry': ctx.arc(ex, fy + 4, 12, 1.15 * math.pi, 1.85 * math.pi)
            else: ctx.arc(ex, fy - 6, 12, 0.15 * math.pi, 0.85 * math.pi)
            ctx.stroke()
        else:
            eye(ctx, ex, fy, 0.9, blink_at(t, 2.1))
        ctx.set_source_rgb(*INK); ctx.set_line_width(5)   # sad brows
        ctx.move_to(ex - side * 18, fy - 22); ctx.line_to(ex + side * 12, fy - 34); ctx.stroke()
    if mood == 'cry' and tk < 0.05:
        ctx.new_path(); ctx.arc(0, fy + 48, 18, 1.15 * math.pi, 1.85 * math.pi); ctx.set_line_width(6); ctx.stroke()
    else:
        o = max(tk, 0.5 if mood == 'joy' else 0.0)
        ctx.new_path(); ctx.move_to(-24, fy + 32); ctx.curve_to(-18, fy + 32 + 34 * o + 6, 18, fy + 32 + 34 * o + 6, 24, fy + 32)
        ctx.close_path(); ctx.set_source_rgb(*hexc('7a2a20')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    # hanky
    hx, hy = Wd + 50, fy - 20 + 10 * math.sin(t * 7)
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.move_to(Wd, fy + 20); ctx.line_to(hx, hy); ctx.stroke()
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(math.sin(t * 7) * 0.4)
    ctx.move_to(0, 0); ctx.curve_to(30, -20, 50, 10, 60, 40); ctx.curve_to(30, 30, 10, 50, -10, 40); ctx.close_path()
    fill_stroke(ctx, (1, 1, 1), 4); ctx.restore()
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.move_to(-Wd, fy + 20); ctx.line_to(-Wd - 40, fy + 60); ctx.stroke()
    ellipse(ctx, -Wd - 44, fy + 64, 14, 12); fill_stroke(ctx, (1, 1, 1), 4)
    ctx.restore()
    if mood in ('cry', 'joy'):   # fountain tears (drawn unrotated, world space)
        for side in (-1, 1):
            for k in range(7):
                ph = (t * 1.7 + k / 7) % 1
                ex = x + side * 30 * s
                ey = yf - jump - (H - 110 + 4) * s - sob * s
                px = ex + side * ph * 150 * s; py = ey - 60 * s * math.sin(ph * math.pi) + ph * 70 * s
                ctx.set_source_rgba(*TEAR, 0.9 * (1 - ph * 0.6)); ctx.arc(px, py, 8 * s * (1 - ph * 0.4), 0, 2 * math.pi); ctx.fill()

# ================================================================ dialogue plumbing
HOST_O, HOST_C, FLOOR = 235, 860, 1560
BUB = {"ovinho": dict(c=(370, 1150), tail=(HOST_O + 40, 1270), col=(1, 1, 1)),
       "canela": dict(c=(690, 1080), tail=(HOST_C - 20, 1200), col=hexc('ffe3f1'))}
GUEST_COL = {"pao": hexc('fff0d4'), "leite": hexc('e2efff')}   # episodes may add colours
GUEST_BUB = {}   # set by the episode: {scene: ((cx, cy), (tail_x, tail_y))} or {scene: {who: (...)}}

def Ln(name, i):
    l = TIM[name]["lines"][i]; return l["start"], l["dur"], l["start"] + l["dur"]

NARRATOR = "canela"   # quem "narra" os passos (fala 'narr' mexe a boca deste personagem)
CAPTION_NAME = "DONA CANELA"   # nome no selo da legenda da narração

def speaking(name, t, who):
    for l in TIM[name]["lines"]:
        w = NARRATOR if l["who"] == "narr" else l["who"]
        if w == who and l["start"] + 0.03 <= t <= l["start"] + l["dur"]: return True
    return False

def narr_progress(name, t, i=0):
    """0..1 progress through the i-th narration line of a scene (for syncing practical actions)."""
    k = [l for l in TIM[name]["lines"] if l["who"] == "narr"][i]
    return clamp((t - k["start"]) / k["dur"])

def caption(ctx, text, p):
    """Legenda da narração no balcão (parte de baixo da tela)."""
    if p <= 0: return
    a = clamp(p / 0.08)
    font(ctx, 44); lines = wrap(ctx, text, 900)
    h = 40 + 56 * len(lines); y0 = 1880 - h
    ctx.save(); ctx.translate(0, (1 - ease_out(a)) * 60)
    rrect(ctx, 50, y0, W - 100, h, 30); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve()
    ctx.set_line_width(6); ctx.set_source_rgb(*INK); ctx.stroke()
    font(ctx, 28); nw = ctx.text_extents(CAPTION_NAME).x_advance + 50
    rrect(ctx, 50, y0 - 26, nw, 50, 25); fill_stroke(ctx, hexc('c47a3c'), 5)
    text_c(ctx, CAPTION_NAME, 50 + nw / 2, y0 + 10, 28, (1, 1, 1))
    for i, l in enumerate(lines):
        text_c(ctx, l, W / 2, y0 + 62 + i * 56, 44)
    ctx.restore()

def draw_dialogue(ctx, name, t):
    for l in TIM[name]["lines"]:
        if l["start"] <= t <= l["start"] + l["dur"] + 0.3:
            p = max(0.001, clamp((t - l["start"]) / 1.0))
            who = l["who"]
            if who == "narr":
                caption(ctx, l["text"], p); continue
            if who in BUB:
                b = BUB[who]; c, tail, col = b["c"], b["tail"], b["col"]
            else:
                g = GUEST_BUB.get(name, ((540, 580), (540, 760)))
                c, tail = g[who] if isinstance(g, dict) else g
                col = GUEST_COL.get(who, hexc('fff6c9'))
            bubble(ctx, c[0], c[1], l["text"], p, tail[0], tail[1], size=44, maxw=560, color=col)

def powder(ctx, t, t0, t1, src, dst, n=80, seed=3, spread=60):
    """cinnamon-sugar flying from src to dst between t0 and t1"""
    if t < t0: return
    rnd = random.Random(seed)
    for i in range(n):
        off = rnd.uniform(0, 1); sp = rnd.uniform(0.6, 1.2)
        ph = ((t - t0) * sp * 0.9 + off)
        if t - t0 < off / (sp * 0.9) * 0 + 0 and False: continue
        if ph > 1 and t > t1: continue
        ph = ph % 1
        x = lerp(src[0], dst[0], ph) + rnd.uniform(-spread, spread)
        y = lerp(src[1], dst[1], ph) - math.sin(ph * math.pi) * 160 + rnd.uniform(-spread, spread) * 0.6
        ctx.set_source_rgb(*[hexc('8a4a1b'), hexc('ffffff'), hexc('c47a3c')][i % 3])
        ctx.arc(x, y, 4.5, 0, 2 * math.pi); ctx.fill()


def counter(ctx, n, total, label, p, x=540, y=548):
    """contador grande que pula a cada ingrediente que entra: '2/3 OVOS' (total=0 -> só o rótulo)"""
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

# ================================================================ runner
def load_episode(path):
    """Executes the episode file inside this module's namespace (it uses the drawing helpers above)."""
    dp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dolls.py")
    exec(compile(open(dp, encoding="utf-8").read(), dp, "exec"), globals())   # bonequinhos humanos
    code = open(path, encoding="utf-8").read()
    exec(compile(code, path, "exec"), globals())
    return [(n, SCENE_FUNCS[n], TIM[n]["T"]) for n in ORDER]

def top_banner(ctx, t, text):
    """Título enfático fixo no topo do vídeo (o episódio define TOP_BANNER = "TEXTO")."""
    size = 76; font(ctx, size)
    while ctx.text_extents(text).x_advance > 960 and size > 40: size -= 2; font(ctx, size)
    w = ctx.text_extents(text).x_advance + 60
    ctx.save(); ctx.translate(W / 2, 92); ctx.rotate(-0.02 + 0.012 * math.sin(t * 3))
    sc = 1 + 0.025 * math.sin(t * 6); ctx.scale(sc, sc)
    rrect(ctx, -w / 2 + 6, -58 + 10, w, 112, 30); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    rrect(ctx, -w / 2, -58, w, 112, 30); fill_stroke(ctx, hexc('ffd23f'), 7)
    text_c(ctx, text, 0, size * 0.36, size, RED, outline=(1, 1, 1), ow=14)
    ctx.restore()

def frame(fn, t, T):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    fn(ctx, t, T)
    if globals().get("TOP_BANNER"): top_banner(ctx, t, TOP_BANNER)
    if t < 0.12:
        ctx.set_source_rgba(1, 1, 1, 1 - t / 0.12); ctx.paint()
    return surf

if __name__ == "__main__":
    # engine.py EPISODE.py still SCENE T   |   engine.py EPISODE.py scene SCENE
    SCENES = load_episode(sys.argv[1])
    mode = sys.argv[2]
    if mode == "still":
        name, t = sys.argv[3], float(sys.argv[4])
        for n, fn, T in SCENES:
            if n == name: frame(fn, t, T).write_to_png(f"still_{n}_{t}.png")
    elif mode == "scene":
        name = sys.argv[3]
        os.makedirs("scenes", exist_ok=True)
        for idx, (n, fn, T) in enumerate(SCENES):
            if n != name: continue
            tmp = f"scenes/{idx:02d}_{n}.tmp.mp4"
            proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                                     "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset",
                                     "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-f", "mp4", tmp], stdin=subprocess.PIPE)
            for f in range(int(round(T * FPS))):
                proc.stdin.write(bytes(frame(fn, f / FPS, T).get_data()))
            proc.stdin.close()
            if proc.wait() == 0: os.replace(tmp, f"scenes/{idx:02d}_{n}.mp4")
