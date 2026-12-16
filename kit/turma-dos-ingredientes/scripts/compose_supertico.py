"""Família Gargalhada 2D (Veo): "SUPER TICO vs o Monstro do Feijão" — continuação do debate do feijão.
Rodar na pasta com v/C1..C6.mp4 (Veo com falas nativas) e narr.mp3 (narrador de trailer, entra no C3)."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
os.makedirs("seg", exist_ok=True); os.makedirs("ov", exist_ok=True)
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FB = next((p for p in ["/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf",
                       "/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf"] if os.path.exists(p)), F)
M = "/home/claude/turma-dos-ingredientes-videos/kit/turma-dos-ingredientes/assets/music.mp3"
def run(a): subprocess.run(a, check=True)
def font(s, b=False): return ImageFont.truetype(FB if b else F, s)
def dur(p, s="a"):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", p]))
def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur: out.append(cur); cur = w
        else: cur = t
    return out + [cur]

HOOK = "O Tico virou SUPER-HERÓI!"
COL = {"VÓ NENA": (150, 90, 200, 255), "VÔ BETO": (60, 120, 200, 255), "SUPER TICO": (220, 40, 40, 255), "NARRADOR": (30, 30, 30, 255)}

def hook(d, text=HOOK):
    f = font(58, True); lines = wrap(d, text, f, 880); lh = 74
    h = lh * len(lines) + 50; y0 = 90
    w = max(d.textlength(l, font=f) for l in lines) + 80
    d.rounded_rectangle([W / 2 - w / 2, y0, W / 2 + w / 2, y0 + h], radius=26, fill=(255, 255, 255, 250))
    for i, l in enumerate(lines):
        d.text((W / 2, y0 + 25 + i * lh), l, font=f, fill=(15, 15, 15), anchor="mt")

def handle(d):
    y = H - 150
    d.rounded_rectangle([W / 2 - 250, y - 30, W / 2 + 250, y + 30], radius=30, fill=(0, 0, 0, 150))
    d.text((W / 2, y), "@focusanimation1124", font=font(40, True), fill="white", anchor="mm")

def overlay(name, caption, who, hook_text=HOOK, big=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    hook(d, hook_text)
    if big:
        f = font(84, True)
        for i, l in enumerate(wrap(d, big, f, 960)):
            d.text((W / 2, 1180 + i * 100), l, font=f, fill=(255, 216, 77), anchor="mt", stroke_width=11, stroke_fill=(15, 10, 8))
    if caption:
        f = font(58, True); lines = wrap(d, caption.upper(), f, 940); lh = 72
        y0 = H - 300 - lh * len(lines)
        if who:
            tw = d.textlength(who, font=font(38, True)) + 50
            d.rounded_rectangle([W / 2 - tw / 2, y0 - 66, W / 2 + tw / 2, y0 - 8], radius=29, fill=COL[who])
            d.text((W / 2, y0 - 37), who, font=font(38, True), fill="white", anchor="mm")
        for i, l in enumerate(lines):
            d.text((W / 2, y0 + i * lh), l, font=f, fill=(255, 230, 0), anchor="mt", stroke_width=10, stroke_fill=(10, 10, 10))
    handle(d)
    im.save(f"ov/{name}.png")

VF = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},format=yuv420p"
# Veo: cenas de 8 s com diálogo nativo; legendas por intervalo (t0, t1, quem, fala, destaque)
CENAS = [
    ("C1", [(0, 3.0, "VÓ NENA", "Feijão vai por cima!", None),
            (3.0, 6, "VÔ BETO", "Por baixo, Nena!", None)]),
    ("C2", [(0, 3.0, None, None, "MONSTRO DO FEIJÃO!"),
            (3.0, 6, "VÔ BETO", "Socorro! O feijão criou vida!", None)]),
    ("C3", [(0, 4.2, "NARRADOR", "Quando o feijão ameaça afogar o arroz... surge...", None),
            (4.2, 6, None, None, "SUPER TICO!")]),
    ("C4", [(0, 3.2, "SUPER TICO", "Cada um no seu ladinho!", None),
            (3.2, 6, None, None, None)]),
    ("C5", [(0, 4, "VÓ NENA", "Tico, meu herói! Você é da família, sim!", None)]),
    ("C6", [(0, 4.0, "SUPER TICO", "Então, vó... agora a senhora coloca o feijão do ladinho do arroz?", None),
            (4.0, 8, "VÓ NENA", "Esse menino não é da nossa família!", None)]),
]
parts = []
for name, subs in CENAS:
    src = f"v/{name}.mp4"; d = dur(src, "v")
    inputs, chain, last = ["-i", src], f"[0:v]{VF}[b0]", "b0"
    for k, (t0, t1, who, cap, big) in enumerate(subs):
        hk = HOOK
        overlay(f"{name}{k}", cap, who, hook_text=hk, big=big)
        inputs += ["-i", f"ov/{name}{k}.png"]
        chain += f";[{last}][{k+1}:v]overlay=0:0:enable='between(t,{t0},{min(t1, d)})'[b{k+1}]"; last = f"b{k+1}"
    out = f"seg/{name}.mp4"
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", chain + f";[{last}]format=yuv420p[v];[0:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.3[a]",
         "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", out])
    parts.append(out)

open("list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
     "-c:a", "aac", "-b:a", "192k", "body.mp4"])
T = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "body.mp4"]))
# rabo de 2,8 s: último quadro congelado + pergunta
overlay("Q", None, None, hook_text="Na sua casa: por cima, por baixo ou do ladinho?", big="COMENTA AÍ!")
run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", "body.mp4", "-frames:v", "1", "last.png"])
run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "2.8", "-i", "last.png", "-i", "ov/Q.png", "-f", "lavfi", "-t", "2.8", "-i", "anullsrc=r=44100:cl=stereo",
     "-filter_complex", f"[0:v]{VF}[b];[b][1:v]overlay=0:0,format=yuv420p[v]", "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "tail.mp4"])
open("list2.txt", "w").write(f"file '{os.path.abspath('body.mp4')}'\nfile '{os.path.abspath('tail.mp4')}'\n")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list2.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "body2.mp4"])
T = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "body2.mp4"]))
c3 = sum(dur(f"v/{n}.mp4", "v") for n in ["C1", "C2"]) + 0.2
ms = int(c3 * 1000)
fc = (f"[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.8,adelay={ms}|{ms},apad=whole_dur={T}[n];"
      f"[n]asplit[nm][sc];[0:a][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[bg];"
      f"[2:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.06,atrim=0:{T},afade=t=out:st={T-1.5}:d=1.5[mus];"
      f"[bg][nm][mus]amix=inputs=3:normalize=0,alimiter=limit=0.95[a]")
run(["ffmpeg", "-v", "error", "-y", "-i", "body2.mp4", "-i", "narr.mp3", "-stream_loop", "-1", "-i", M, "-filter_complex", fc,
     "-map", "0:v", "-map", "[a]", "-t", f"{T:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "super_tico.mp4"])
print("ok", T)
