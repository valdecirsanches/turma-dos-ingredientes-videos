"""Meme 2D em LISTA — "Coisas que eu faria se ficasse doida" (Dona Cleide).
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

TITLE = "Coisas que eu faria se ficasse doida"
CLIPS = ["V0", "V1", "V2", "V3", "V4", "V5"]
# (início no vídeo, trecho em narr.mp3 ini, fim, número, legenda)
NARR = [(0.4, 0.05, 2.95, None, None),
        (4.3, 3.15, 8.65, "1", "Responder o \"bom dia\" do grupo da família com um áudio de 11 minutos"),
        (10.3, 8.85, 14.0, "2", "Apertar todos os botões do elevador e descer no 1º andar"),
        (16.3, 14.05, 18.87, "3", "Encher o pote de brigadeiro antes do parabéns"),
        (22.2, 19.15, 24.8, "4", "Entrar na reunião do trabalho fantasiada de carnaval"),
        (28.3, 24.85, 27.7, None, "Ainda bem que eu sou uma pessoa muito equilibrada...")]
FINAL_Q = ("E você, qual faria?", "COMENTA AÍ!")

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
    t0 = n[0]; t1 = (NARR[i + 1][0] - 0.05) if i + 1 < len(NARR) else T - 3.0
    fc += f"[{last}][{6 + k}:v]overlay=0:0:enable='between(t,{t0:.2f},{t1:.2f})'[v{k + 1}];"; last = f"v{k + 1}"
fc += f"[{last}][3:v]overlay=0:0:enable='gte(t,{T - 3.0:.2f})'[vout];"
na = []
for k, n in enumerate(NARR):
    ms = int(n[0] * 1000)
    fc += f"[1:a]atrim={n[1]}:{n[2]},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume=1.6,adelay={ms}|{ms}[n{k}];"
    na.append(f"[n{k}]")
pops = [n[0] for n in NARR if n[3]]
fc += f"[4:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.8,asplit={len(pops)}" + "".join(f"[p{k}]" for k in range(len(pops))) + ";"
for k, t in enumerate(pops):
    ms = int((t - 0.15) * 1000); fc += f"[p{k}]adelay={ms}|{ms}[pd{k}];"; na.append(f"[pd{k}]")
fc += "".join(na) + f"amix=inputs={len(na)}:normalize=0,apad=whole_dur={T}[fg];"
fc += f"[5:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.07,atrim=0:{T},afade=t=out:st={T - 1.5}:d=1.5[mus];"
fc += "[fg]asplit[fm][sc];[0:a][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=250[bg];"
fc += "[bg][fm][mus]amix=inputs=3:normalize=0,alimiter=limit=0.95[aout]"
run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
     "-t", str(T), "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k",
     "-movflags", "+faststart", "lista2d.mp4"])
print("ok", T)
