"""Caricatura 2D grotesca — "O GPS mais sincero do Brasil" (Seu Genésio). Derivado de compose_lista2d.py.
Rodar na pasta de trabalho com v/V0..V5.mp4 (Veo 2D, sem fala) e narr.mp3 (narração única, eleven_v4).
Formato: caixa branca com o título no topo, número grande + legenda amarela por item, pop em cada item,
trilha baixinha, pergunta final para comentar."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
os.makedirs("seg", exist_ok=True); os.makedirs("ov", exist_ok=True)
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FB = next((p for p in ["/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf",
                       "/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf"] if os.path.exists(p)), F)
ASSETS = "/home/claude/turma-dos-ingredientes-videos/kit/turma-dos-ingredientes/assets"
def run(a): subprocess.run(a, check=True)
def font(s, b=False): return ImageFont.truetype(FB if b else F, s)
def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur: out.append(cur); cur = w
        else: cur = t
    return out + [cur]

TITLE = "O GPS mais sincero do Brasil"
CLIPS = ["V0", "V1", "V2", "V3", "V4", "V5"]
# (início no vídeo, trecho em narr.mp3 ini, fim, número, legenda)
NARR = [(1.4, 0.05, 1.45, None, "GPS: Iniciando rota."),
        (4.4, 1.62, 9.3, None, "Em 300 metros, vire à direita. Ou à esquerda. Sinceramente, tanto faz. Você já está atrasado."),
        (12.3, 9.38, 14.2, None, "Atenção! Radar à frente! ... Mentira. Só queria ver você frear."),
        (18.3, 14.35, 19.1, None, "Recalculando rota... Recalculando... suas escolhas de vida."),
        (24.3, 19.40, 24.86, None, "Você chegou ao seu destino: a academia que você paga desde janeiro. Portas travadas."),
        (30.3, 24.88, 29.0, None, "Eu destravo depois de 30 abdominais. ... Faltam 29.")]
FINAL_AT = 1.6  # segundos finais com a pergunta
FINAL_Q = ("Quantas você aguentaria?", "COMENTA AÍ!")

def title_box(d):
    f = font(60, True); lines = wrap(d, TITLE, f, 900); lh = 76
    h = lh * len(lines) + 50; y0 = 90
    w = max(d.textlength(l, font=f) for l in lines) + 90
    d.rounded_rectangle([W / 2 - w / 2, y0, W / 2 + w / 2, y0 + h], radius=28, fill=(255, 255, 255, 250))
    for i, l in enumerate(lines):
        d.text((W / 2, y0 + 25 + i * lh), l, font=f, fill=(15, 15, 15), anchor="mt")

def handle(d):
    y = H - 150
    d.rounded_rectangle([W / 2 - 250, y - 30, W / 2 + 250, y + 30], radius=30, fill=(0, 0, 0, 150))
    d.text((W / 2, y), "@focusanimation1124", font=font(40, True), fill="white", anchor="mm")

def base_ov():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    title_box(d); handle(d); im.save("ov/base.png")

def item_ov(i, num, text):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font(58, True); lines = wrap(d, text.upper(), f, 940); lh = 72
    y0 = H - 290 - lh * len(lines)
    if num:
        r = 70; cy = y0 - r - 30
        d.ellipse([W / 2 - r, cy - r, W / 2 + r, cy + r], fill=(255, 216, 0, 255), outline=(10, 10, 10, 255), width=8)
        d.text((W / 2, cy + 4), num, font=font(96, True), fill=(10, 10, 10), anchor="mm")
    for k, l in enumerate(lines):
        d.text((W / 2, y0 + k * lh), l, font=f, fill=(255, 230, 0), anchor="mt", stroke_width=10, stroke_fill=(10, 10, 10))
    im.save(f"ov/i{i}.png")

def final_ov():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W / 2, 1330), FINAL_Q[0], font=font(64, True), fill="white", anchor="mm", stroke_width=9, stroke_fill=(10, 10, 10))
    d.text((W / 2, 1450), FINAL_Q[1], font=font(100, True), fill=(255, 216, 77), anchor="mm", stroke_width=12, stroke_fill=(15, 10, 8))
    im.save("ov/q.png")

base_ov(); final_ov()
for i, n in enumerate(NARR):
    if n[4]: item_ov(i, n[3], n[4])

VF = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},format=yuv420p"
for n in CLIPS:
    run(["ffmpeg", "-v", "error", "-y", "-i", f"v/{n}.mp4", "-vf", VF, "-af", "aresample=48000,volume=0.8",
         "-ac", "2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-b:a", "192k", f"seg/{n}.mp4"])
with open("seg/list.txt", "w") as fh:
    for n in CLIPS: fh.write(f"file '{n}.mp4'\n")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "seg/list.txt", "-c", "copy", "body.mp4"])
T = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "body.mp4"]))

items = [(i, n) for i, n in enumerate(NARR) if n[4]]
inputs = ["-i", "body.mp4", "-i", "narr.mp3", "-i", "ov/base.png", "-i", "ov/q.png",
          "-i", f"{ASSETS}/pop.mp3", "-i", f"{ASSETS}/music.mp3"]
for i, _ in items: inputs += ["-i", f"ov/i{i}.png"]
fc = "[0:v][2:v]overlay=0:0[v0];"; last = "v0"
for k, (i, n) in enumerate(items):
    t0 = n[0]; t1 = (NARR[i + 1][0] - 0.05) if i + 1 < len(NARR) else T - FINAL_AT
    fc += f"[{last}][{6 + k}:v]overlay=0:0:enable='between(t,{t0:.2f},{t1:.2f})'[v{k + 1}];"; last = f"v{k + 1}"
fc += f"[{last}][3:v]overlay=0:0:enable='gte(t,{T - FINAL_AT:.2f})'[vout];"
na = []
for k, n in enumerate(NARR):
    ms = int(n[0] * 1000)
    fc += f"[1:a]atrim={n[1]}:{n[2]},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume=1.6,adelay={ms}|{ms}[n{k}];"
    na.append(f"[n{k}]")
pops = [12.3, 24.3 + 4.3]
fc += f"[4:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.8,asplit={len(pops)}" + "".join(f"[p{k}]" for k in range(len(pops))) + ";"
for k, t in enumerate(pops):
    ms = int((t - 0.15) * 1000); fc += f"[p{k}]adelay={ms}|{ms}[pd{k}];"; na.append(f"[pd{k}]")
fc += "".join(na) + f"amix=inputs={len(na)}:normalize=0,apad=whole_dur={T}[fg];"
fc += f"[5:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.07,atrim=0:{T},afade=t=out:st={T - 1.5}:d=1.5[mus];"
fc += "[fg]asplit[fm][sc];[0:a][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=250[bg];"
fc += "[bg][fm][mus]amix=inputs=3:normalize=0,alimiter=limit=0.95[aout]"
run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
     "-t", str(T), "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k",
     "-movflags", "+faststart", "gps_sincero.mp4"])
print("ok", T)
