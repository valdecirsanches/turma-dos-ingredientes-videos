"""Monta um episódio da CHEF LIA (estilo vídeo de receita real + boneca 3D que fala).

Uso:  python3 lia_build.py EPISODIO.json PASTA_MIDIA "Saida.mp4"

PASTA_MIDIA tem: narr_0.wav ... narr_N.wav (uma por fala, de split_lines.py) e as imagens/vídeos citados no JSON.
Abertura (lia_ola.mp4, "Oi docinho! Eu sou a Lia!") e despedida (lia_beijo.mp4, "...com carinho. Beijinho!")
vêm prontas de assets/lia/ e NÃO custam créditos. Veja episodes/lia_modelo.json para o formato.
"""
import cairo, json, math, os, random, re, subprocess, sys, wave

K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(K, "assets")
EP = json.load(open(sys.argv[1], encoding="utf-8"))
M = sys.argv[2]
OUT = sys.argv[3]
TMP = os.path.abspath("lia_tmp"); os.makedirs(TMP, exist_ok=True)
W, H, FPS = 1080, 1920, 30
FONT = "Poppins"
PINK = (1.0, 0.42, 0.62); YEL = (1.0, 0.88, 0.30); LILAC = (0.55, 0.42, 0.85)
OLA, BEIJO = 2.1667, 1.58
GAP = 0.28
END_CARD = 3.6

def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)

# ------------------------------------------------------------------ linha do tempo
lines = EP["lines"]
t = OLA
for i, L in enumerate(lines):
    L["wav"] = os.path.join(M, f"narr_{i}.wav")
    L["d"] = dur(L["wav"])
    L["v0"] = t                      # início do visual
    L["a0"] = t + GAP                # início da fala
    L["a1"] = L["a0"] + L["d"]
    t = L["a1"] + GAP
    L["v1"] = t
    # palavras com tempo proporcional ao nº de letras (a fala ocupa ~ do 0.06s ao fim-0.08s)
    ws = L["text"].split()
    tot = sum(len(w) + 2 for w in ws)
    s0, s1 = L["a0"] + 0.06, L["a1"] - 0.08
    acc, L["words"] = 0, []
    for w in ws:
        a = s0 + (s1 - s0) * acc / tot; acc += len(w) + 2
        L["words"].append({"text": w, "start": a, "end": s0 + (s1 - s0) * acc / tot})
T_BEIJO = t
T_CARD = T_BEIJO + BEIJO
TOTAL = T_CARD + END_CARD

def word_t(L, key, default=None):
    key = key.lower()
    for w in L["words"]:
        if key in re.sub(r"[^\wà-ú]", "", w["text"].lower()):
            return w["start"]
    return L["a0"] if default is None else default

# ------------------------------------------------------------------ vídeo-base
VF = "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p"
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-an"]
def run(args): subprocess.run(["ffmpeg", "-v", "error", "-y"] + args, check=True)

segs = []
def seg_kb(img, d, z0, z1, out):
    n = round(d * FPS)
    run(["-loop", "1", "-i", img, "-vf",
         f"scale=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps={FPS},setsar=1,format=yuv420p",
         "-frames:v", str(n)] + ENC + [out])
def seg_clip(vid, d, out, speed=1.0):
    run(["-i", vid, "-vf", f"setpts={speed}*PTS,{VF},tpad=stop_mode=clone:stop_duration=30", "-t", f"{d:.3f}"] + ENC + [out])

run(["-i", os.path.join(A, "lia", "lia_ola.mp4"), "-vf", VF, "-t", f"{OLA:.3f}"] + ENC + [f"{TMP}/s00.mp4"]); segs.append("s00.mp4")
for i, L in enumerate(lines):
    d = L["v1"] - L["v0"]; out = f"{TMP}/s{i+1:02d}.mp4"
    src = os.path.join(M, L["media"])
    if src.endswith(".mp4"):
        vd = dur(src)
        seg_clip(src, d, out, speed=min(1.6, max(1.0, d / vd)) if L.get("stretch", True) else 1.0)
    else:
        z = (1.0, 1.09) if i % 2 == 0 else (1.09, 1.0)
        seg_kb(src, d, *z, out)
    segs.append(os.path.basename(out))
run(["-i", os.path.join(A, "lia", "lia_beijo.mp4"), "-vf", VF, "-t", f"{BEIJO:.3f}"] + ENC + [f"{TMP}/s98.mp4"]); segs.append("s98.mp4")
seg_kb(os.path.join(M, EP.get("final_image", lines[-1]["media"] if not lines[-1]["media"].endswith(".mp4") else "pronto.png")),
       END_CARD, 1.0, 1.06, f"{TMP}/s99.mp4"); segs.append("s99.mp4")
open(f"{TMP}/list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
run(["-f", "concat", "-safe", "0", "-i", f"{TMP}/list.txt", "-c", "copy", f"{TMP}/base.mp4"])

# ------------------------------------------------------------------ áudio
mj = json.load(open(os.path.join(A, "music.json")))
at, ln, base = mj["phrase"]["at"], mj["phrase"]["len"], mj["base"]
parts, have = [(0, at)], at
while have + (base - (at - ln)) < TOTAL + 0.5:
    parts.append((at - ln, at)); have += ln
parts.append((at - ln, base))
ins = ["-i", os.path.join(A, "music.mp3"), "-i", os.path.join(A, "lia", "lia_ola.mp4"), "-i", os.path.join(A, "lia", "lia_beijo.mp4")]
fc = [f"[0]aresample=48000,asplit={len(parts)}" + "".join(f"[m{k}]" for k in range(len(parts))) + ";"]
fc += [f"[m{k}]atrim={a}:{b},asetpts=PTS-STARTPTS[mm{k}];" for k, (a, b) in enumerate(parts)]
fc.append("".join(f"[mm{k}]" for k in range(len(parts))) + f"concat=n={len(parts)}:v=0:a=1,atrim=0:{TOTAL:.2f},volume=0.20,"
          f"afade=t=out:st={TOTAL-2:.2f}:d=2[mus];")
mix = ["[voz]"]
voz = [f"[1:a]aresample=48000,adelay=0|0[o];", f"[2:a]aresample=48000,adelay={int(T_BEIJO*1000)}|{int(T_BEIJO*1000)}[b];"]
vl = ["[o]", "[b]"]
idx = 3
for i, L in enumerate(lines):
    ins += ["-i", L["wav"]]
    ms = int(L["a0"] * 1000)
    voz.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[n{i}];"); vl.append(f"[n{i}]"); idx += 1
fc += voz
fc.append("".join(vl) + f"amix=inputs={len(vl)}:normalize=0,apad=whole_dur={TOTAL:.2f},asplit[voz][sc];")
fc.append("[mus][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[duck];")
mix.append("[duck]")
# efeitos
ev = []
for L in lines:
    for nome, chave, *cnt in L.get("ing", []):
        ev.append(("pop", word_t(L, chave), 0.45))
    if any(g["kind"] == "burst" for g in L.get("gags", [])):
        ev.append(("pop", word_t(L, [g for g in L["gags"] if g["kind"] == "burst"][0]["word"]), 0.6))
    if "tcharam" in L["text"].lower():
        ev.append(("sparkle", word_t(L, "tcharam"), 0.7))
ev.append(("sparkle", T_CARD + 0.05, 0.55))
for k, (nm, tt, vol) in enumerate(ev):
    ins += ["-i", os.path.join(A, nm + ".mp3")]
    ms = int(tt * 1000)
    fc.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},adelay={ms}|{ms}[e{k}];"); mix.append(f"[e{k}]"); idx += 1
fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[out]")
run(ins + ["-filter_complex", "".join(fc), "-map", "[out]", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", f"{TMP}/mix.m4a"])

# ------------------------------------------------------------------ overlays (cairo)
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def pop(t, t0, d=0.25):
    if t < t0: return 0
    x = (t - t0) / d
    return 1 if x >= 1 else math.sin(x * math.pi * 0.5) * (1 + 0.25 * math.sin(x * math.pi))
def font(ctx, size, bold=True):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
def otext(ctx, txt, x, y, size, fill=(1, 1, 1), stroke=(0, 0, 0), sw=None, center=True, alpha=1):
    font(ctx, size); e = ctx.text_extents(txt)
    ctx.move_to(x - (e.width / 2 + e.x_bearing) if center else x, y); ctx.text_path(txt)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(*stroke, alpha); ctx.set_line_width(sw or size * 0.16); ctx.stroke_preserve()
    ctx.set_source_rgba(*fill, alpha); ctx.fill()
def heart(ctx, x, y, s, col=PINK, a=1):
    if s <= 0.5 or a <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0.35); ctx.curve_to(-1.1, -0.35, -0.55, -1.15, 0, -0.55); ctx.curve_to(0.55, -1.15, 1.1, -0.35, 0, 0.35)
    ctx.close_path(); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, a * 0.9); ctx.set_line_width(4); ctx.stroke_preserve(); ctx.set_source_rgba(*col, a); ctx.fill()
def sparkle(ctx, x, y, r, a=1):
    ctx.save(); ctx.translate(x, y)
    for k in range(8):
        ang = -math.pi / 2 + k * math.pi / 4; rr = r if k % 2 == 0 else r * 0.24
        (ctx.move_to if k == 0 else ctx.line_to)(math.cos(ang) * rr, math.sin(ang) * rr)
    ctx.close_path(); ctx.restore(); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
def pill(ctx, x, y, txt, size, bg, fg=(1, 1, 1), s=1, center=True):
    if s <= 0.02: return 0
    font(ctx, size); e = ctx.text_extents(txt); w, h = e.x_advance + size * 1.1, size * 1.55
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ox = -w / 2 if center else 0
    rrect(ctx, ox + 4, -h / 2 + 7, w, h, h / 2); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill()
    rrect(ctx, ox, -h / 2, w, h, h / 2); ctx.set_source_rgb(*bg); ctx.fill_preserve()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(ox + size * 0.55, size * 0.36); ctx.set_source_rgb(*fg); ctx.show_text(txt); ctx.restore()
    return w
def face(ctx, x, y, s, t, col=(1, 0.97, 0.9), mood="scared"):
    """carinha fofa (ovo, morango, chocolate...) — cor do corpo em col"""
    if s < 0.02: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(math.sin(t * 9) * 0.08)
    ctx.save(); ctx.scale(1, 1.2); ctx.arc(0, 0, 60, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*col); ctx.fill_preserve(); ctx.set_source_rgb(0.35, 0.25, 0.2); ctx.set_line_width(5); ctx.stroke()
    for ex in (-20, 20):
        if mood == "happy":
            ctx.arc(ex, -10, 10, math.pi, 2 * math.pi); ctx.set_source_rgb(0.2, 0.15, 0.1); ctx.set_line_width(5); ctx.stroke()
        else:
            ctx.arc(ex, -12, 14, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(0.2, 0.15, 0.1); ctx.set_line_width(3); ctx.stroke()
            ctx.arc(ex + math.sin(t * 6) * 3, -10, 6, 0, 2 * math.pi); ctx.fill()
    if mood == "happy":
        ctx.arc(0, 14, 16, 0, math.pi); ctx.set_source_rgb(0.55, 0.2, 0.2); ctx.fill()
    else:
        ctx.arc(0, 22, 11, 0, 2 * math.pi); ctx.set_source_rgb(0.55, 0.2, 0.2); ctx.fill()
        dy = (t * 60) % 40
        ctx.move_to(58, -50 + dy); ctx.curve_to(70, -30 + dy, 50, -30 + dy, 58, -50 + dy); ctx.set_source_rgba(0.5, 0.8, 1, 0.9); ctx.fill()
    for cx in (-38, 38):
        ctx.arc(cx, 12, 10, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.5, 0.6, 0.6); ctx.fill()
    ctx.restore()
def starburst(ctx, x, y, r, s, col, rot, txts):
    if s < 0.02: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for k in range(28):
        ang = k * math.pi / 14; rr = r if k % 2 == 0 else r * 0.78
        (ctx.move_to if k == 0 else ctx.line_to)(math.cos(ang) * rr, math.sin(ang) * rr)
    ctx.close_path(); ctx.set_source_rgb(*col); ctx.fill_preserve(); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(6); ctx.stroke()
    ys = {1: [18], 2: [-20, 42], 3: [-40, 22, 78]}[len(txts)]
    for k, (tx, yy) in enumerate(zip(txts, ys)):
        otext(ctx, tx, 0, yy, [54, 50, 38][k] if len(txts) == 3 else 52, fill=YEL if k == 1 or len(txts) == 1 else (1, 1, 1),
              stroke=(0.6, 0.1, 0.2), sw=8)
    ctx.restore()
def clock(ctx, x, y, r, t):
    if r < 2: return
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*PINK); ctx.set_line_width(9); ctx.stroke()
    ctx.set_source_rgb(0.3, 0.2, 0.25); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for a, l in ((t * 6, 0.75), (t / 2, 0.5)):
        ctx.move_to(0, 0); ctx.line_to(math.sin(a) * r * l, -math.cos(a) * r * l); ctx.stroke()
    ctx.restore()
def snow(ctx, x, y, r, a):
    ctx.save(); ctx.translate(x, y); ctx.set_source_rgba(0.85, 0.95, 1, a); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3): ctx.rotate(math.pi / 3); ctx.move_to(-r, 0); ctx.line_to(r, 0); ctx.stroke()
    ctx.restore()

random.seed(7)
TWINK = [(random.uniform(60, 1020), random.uniform(250, 1700), random.uniform(0, 6), random.uniform(14, 26)) for _ in range(10)]
CONF = [(random.uniform(-1, 1), random.uniform(-1.4, -0.4), random.choice([PINK, YEL, (0.6, 0.85, 1), (0.75, 0.6, 1), (1, 1, 1)]), random.uniform(0, 6)) for _ in range(90)]
HEARTS = [(random.uniform(-260, 260), random.uniform(0.6, 1.1), random.uniform(0, 1)) for _ in range(9)]

# pré-calcula eventos
STEPS, ING, GAGS, CH = [], [], [], []
cur = None
for i, L in enumerate(lines):
    if L.get("step"):
        if cur: cur[1] = L["v0"]
        cur = [L["v0"], None, L["step"]]; STEPS.append(cur)
    for item in L.get("ing", []):
        nome, chave = item[0], item[1]
        n = item[2] if len(item) > 2 else 0
        t0 = word_t(L, chave)
        ING.append((t0, nome, n, [t0 + k * 0.55 for k in range(n)]))
    for g in L.get("gags", []):
        g = dict(g); g["t0"] = word_t(L, g.get("word", ""), L["a0"]) if g.get("word") else L["a0"]
        g["t1"] = L["v1"] + g.get("extra", 0); GAGS.append(g)
    if "tcharam" in L["text"].lower():
        tc = word_t(L, "tcharam"); GAGS.append({"kind": "countdown", "t0": tc - 1.6, "t1": tc}); GAGS.append({"kind": "confetti", "t0": tc, "t1": tc + 3.8})
    # legendas em blocos de até 3 palavras
    blk = []
    for w in L["words"]:
        if blk and (len(blk) >= 3 or re.search(r"[.,!?:]$", blk[-1]["text"])):
            CH.append(blk); blk = []
        blk.append(w)
    CH.append(blk)
if cur: cur[1] = T_BEIJO
CHT = []
for k, c in enumerate(CH):
    s = c[0]["start"] - 0.05
    nx = CH[k + 1][0]["start"] - 0.05 if k + 1 < len(CH) else 999
    CHT.append((s, min(nx, c[-1]["end"] + 0.6), c))
TC = [g for g in GAGS if g["kind"] == "confetti"]
title = EP["title"]

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    doll = t < OLA or T_BEIJO <= t < T_CARD
    for (x, y, ph, r) in TWINK:
        a = max(0, math.sin(t * 2.2 + ph)) ** 3 * 0.8
        if a > 0.02: sparkle(ctx, x, y, r, a)
    if t < T_CARD:
        _pw = pill(ctx, 40, 110, "@focusanimation1124", 38, PINK, center=False); heart(ctx, 40 + _pw + 34, 104, 26 + 3 * math.sin(t * 5), (1, 1, 1))
    for (a, b, txt) in STEPS:
        if a <= t < b: pill(ctx, W / 2, 240, txt, 44, LILAC, s=pop(t, a + 0.1))
    if OLA <= t < T_BEIJO:
        k = 0
        for (t0, nome, n, ts) in ING:
            if t < t0: continue
            lab = f"{nome} {sum(1 for x in ts if t >= x)}/{n}" if n else nome
            s = pop(t, t0, 0.3); y = 340 + k * 78; k += 1
            font(ctx, 36); ww = ctx.text_extents(lab).x_advance + 40
            pill(ctx, 1040 - ww, y, lab, 36, (1, 1, 1), fg=(0.45, 0.25, 0.35), s=s, center=False); heart(ctx, 1040 - ww - 26, y + 2, 18 * s)
    for g in GAGS:
        if not (g["t0"] <= t < g["t1"]): continue
        u = t - g["t0"]; kd = g["kind"]
        if kd == "hearts":
            for (dx, sp, ph) in HEARTS:
                v = (u * sp + ph) % 1.4
                if v <= 1: heart(ctx, 540 + dx + math.sin(v * 7 + ph * 5) * 30, g.get("y", 950) - v * 520, 26 + 14 * ph, PINK, (1 - v) * 0.95)
        elif kd == "face":
            s = pop(t, g["t0"], 0.35)
            face(ctx, g.get("x", 860), g.get("y", 1500), 1.3 * s, t, tuple(g.get("color", (1, 0.97, 0.9))), g.get("mood", "scared"))
        elif kd == "burst":
            starburst(ctx, g.get("x", 300), g.get("y", 1450), 170, pop(t, g["t0"], 0.3), (1, 0.35, 0.45), -0.12 + math.sin(t * 4) * 0.12, g["text"])
        elif kd == "clock":
            s = pop(t, g["t0"], 0.3); clock(ctx, 230, 1480, 95 * s, u * 8)
            if s > 0.5: pill(ctx, 230, 1620, g["text"], 46, PINK, s=s)
        elif kd == "snow":
            a = min(1, u * 3) * min(1, (g["t1"] - t) * 3)
            for k in range(14): snow(ctx, (k * 83 + 40) % W, (u * 180 + k * 157) % 1500 + 260, 16 + (k % 3) * 6, a * 0.85)
            pill(ctx, 240, 1480, g["text"], 44, (0.45, 0.7, 0.95), s=pop(t, g["t0"]))
        elif kd == "badge":
            pill(ctx, g.get("x", 540), g.get("y", 1480), g["text"], 50, PINK, s=pop(t, g["t0"]))
        elif kd == "countdown":
            a = min(1, u * 2.5)
            gr = cairo.RadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1150)
            gr.add_color_stop_rgba(0, 0, 0, 0, 0); gr.add_color_stop_rgba(1, 0, 0, 0, 0.6 * a); ctx.set_source(gr); ctx.paint()
            n = 3 - int(u / 0.5)
            if 1 <= n <= 3:
                ph = (u % 0.5) / 0.5
                otext(ctx, str(n), W / 2, 760, 220 * (1.3 - 0.3 * ease(ph * 2)), fill=YEL, alpha=1 - ph * 0.6)
        elif kd == "confetti":
            for (vx, vy, col, ph) in CONF:
                x = W / 2 + vx * 900 * u; y = 1000 + vy * 1300 * u + 900 * u * u
                if 0 < y < H:
                    ctx.save(); ctx.translate(x, y); ctx.rotate(u * 8 + ph); ctx.rectangle(-11, -6, 22, 12)
                    ctx.set_source_rgba(*col, max(0, 1 - u / 3.8)); ctx.fill(); ctx.restore()
            if u < 1.8:
                s = max(0.02, pop(t, g["t0"], 0.3))
                ctx.save(); ctx.translate(W / 2, 620); ctx.scale(s, s); ctx.rotate(math.sin(u * 10) * 0.05)
                otext(ctx, "TCHARAM!", 0, 0, 150, fill=YEL, stroke=(0.55, 0.15, 0.35), sw=20); ctx.restore()
        elif kd == "comment":
            s = max(0.02, pop(t, g["t0"], 0.35))
            ctx.save(); ctx.translate(780, 1020 + math.sin(t * 3) * 8); ctx.scale(s, s)
            rrect(ctx, -190, -70, 380, 140, 40); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(*PINK); ctx.set_line_width(8); ctx.stroke()
            ctx.move_to(-90, 66); ctx.line_to(-130, 120); ctx.line_to(-40, 66); ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            fs = 64
            font(ctx, fs)
            while ctx.text_extents(g["text"]).x_advance > 260: fs -= 4; font(ctx, fs)
            e = ctx.text_extents(g["text"]); ctx.set_source_rgb(*PINK); ctx.move_to(-e.width / 2 - e.x_bearing + 20, fs * 0.37); ctx.show_text(g["text"])
            heart(ctx, -140, 0, 30); ctx.restore()
    if t < T_CARD:
        in_tc = any(g["t0"] - 0.1 <= t < g["t0"] + 1.5 for g in TC)
        for (s0, e0, c) in CHT:
            if s0 <= t < e0 and not in_tc:
                y = 1560 if doll else 1180; size = 104
                txts = [re.sub(r'["“”]', "", w["text"]).upper() for w in c]
                font(ctx, size)
                while ctx.text_extents(" ".join(txts)).x_advance > 980 and size > 60: size -= 4; font(ctx, size)
                sp = ctx.text_extents(" ").x_advance; wd = [ctx.text_extents(x).x_advance for x in txts]
                x = W / 2 - (sum(wd) + sp * (len(txts) - 1)) / 2
                sc = 0.85 + 0.15 * ease((t - s0) / 0.15)
                ctx.save(); ctx.translate(W / 2, y); ctx.scale(sc, sc); ctx.translate(-W / 2, -y)
                for w, tx, ww in zip(c, txts, wd):
                    if t >= w["start"] - 0.05:
                        act = w["start"] - 0.05 <= t < w["end"] + 0.1
                        jump = -10 * math.sin(min(1, (t - w["start"] + 0.05) / 0.18) * math.pi)
                        otext(ctx, tx, x, y + jump, size, fill=YEL if act else (1, 1, 1), stroke=(0.08, 0.05, 0.08), sw=size * 0.2, center=False)
                    x += ww + sp
                ctx.restore(); break
    if t >= T_CARD:
        u = t - T_CARD; a = min(1, u * 3)
        ctx.set_source_rgba(1, 0.95, 0.97, 0.55 * a); ctx.paint()
        s = max(0.02, pop(t, T_CARD + 0.05, 0.35))
        items = EP["card"]
        hh = 560 + 92 * len(items)
        ctx.save(); ctx.translate(W / 2, 980); ctx.scale(s, s)
        rrect(ctx, -440, -hh / 2, 880, hh, 60); ctx.set_source_rgba(1, 1, 1, 0.96); ctx.fill_preserve()
        ctx.set_source_rgb(*PINK); ctx.set_line_width(10); ctx.stroke()
        y0 = -hh / 2 + 120
        otext(ctx, "RECEITA PRONTA!", 0, y0, 78, fill=PINK, stroke=(1, 1, 1), sw=4)
        ts = 62; font(ctx, ts)
        while ctx.text_extents(title).x_advance > 800: ts -= 4; font(ctx, ts)
        otext(ctx, title, 0, y0 + 90, ts, fill=(0.4, 0.25, 0.35), stroke=(1, 1, 1), sw=2)
        otext(ctx, "para sua festa", 0, y0 + 160, 50, fill=LILAC, stroke=(1, 1, 1), sw=2)
        for k, it in enumerate(items):
            yy = y0 + 270 + k * 92
            if u > 0.25 + k * 0.1:
                heart(ctx, -340, yy - 12, 20); fs = 42; font(ctx, fs, bold=not it.startswith("~"))
                txt = it.lstrip("~")
                while ctx.text_extents(txt).x_advance > 700: fs -= 2; font(ctx, fs, bold=not it.startswith("~"))
                ctx.set_source_rgb(0.3, 0.2, 0.25); ctx.move_to(-300, yy); ctx.show_text(txt)
        otext(ctx, "com carinho, Chef Lia", 0, hh / 2 - 60, 44, fill=PINK, stroke=(1, 1, 1), sw=2)
        ctx.restore()
        for k in range(6): heart(ctx, 120 + k * 168, 330 + 20 * math.sin(t * 3 + k), 26, PINK, a)
    return surf

if os.environ.get("STILL"):
    for tt in os.environ["STILL"].split(","):
        frame(float(tt)).write_to_png(f"{TMP}/ov_{tt}.png")
    print("TOTAL", TOTAL); sys.exit()

p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", f"{TMP}/base.mp4", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                      "-r", str(FPS), "-i", "-", "-i", f"{TMP}/mix.m4a", "-filter_complex", "[0][1]overlay=format=auto,format=yuv420p[v]",
                      "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "copy",
                      "-t", f"{TOTAL:.2f}", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for i in range(int(round(TOTAL * FPS))):
    p.stdin.write(bytes(frame(i / FPS).get_data()))
p.stdin.close(); p.wait()
print("OK", OUT, round(TOTAL, 2))
