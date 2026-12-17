"""Amigo Secreto da Família Bigode — 2D caricato, dublado."""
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

HOOK = "O TIO QUE DEU O PRESENTE MAIS CARO..."
COL = {"TIO ROGÉRIO": (200, 150, 20, 255), "PRIMO KEVIN": (40, 120, 220, 255), "TIA SÔNIA": (210, 60, 40, 255), "VÓ DALVA": (150, 90, 200, 255), "NARRADOR": (30, 30, 30, 255)}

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

# Desenho 2D (Veo sem fala) + diálogos dublados (TTS por personagem). Rodar na pasta com v/V0..V5.mp4 e tts/*.mp3
TT = lambda n: f"tts/{n}.mp3"
def adur(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
# (clipe, [(fala, início, quem, legenda, destaque)])
SCENES = [
    ("V0", [("N0", 0.3, "NARRADOR", "Amigo secreto da família Bigode. Uma regra só: presente de, no mínimo, cem reais.", None)]),
    ("V1", [("T1", 0.2, "TIO ROGÉRIO", "Eu cumpro a regra! Pro meu sobrinho favorito... celular de última geração!", None),
            ("K1", "+0.1", "PRIMO KEVIN", "Tio... você é uma lenda!", None)]),
    ("V2", [("N1", 0.2, "NARRADOR", "Agora... quem tirou o Tio Rogério?", None),
            ("T2", "+0.3", "TIO ROGÉRIO", "UM PENTE?! Eu dei um CELULAR... e ganhei um PENTE de dois reais?!", None)]),
    ("V3", [("K2", 0.3, "PRIMO KEVIN", "Calma, tio. A regra era cem reais, né? Então eu comprei... cinquenta presentes de dois!", None)]),
    ("V4", [("V1", 0.05, "VÓ DALVA", "Rogério, você ganhou o maior presente da festa!", None),
            ("S1", "+0.05", "TIA SÔNIA", "Agora você tem pente até 2050!", None),
            ("T3", "+0.1", "TIO ROGÉRIO", "Isso aqui não é família... é um CIRCO!", None)]),
    ("V5", [("T4", 1.6, "TIO ROGÉRIO", "...Tá bom, tá bom. O apito é bom.", None),
            ("K3", "+0.1", "PRIMO KEVIN", "Ano que vem, tio: cem presentes de um real!", None),
            ("ALL", "+0.1", None, None, "FELIZ ANO NOVO!")]),
]
COL.update({"NARRADOR": (30, 30, 30, 255)})
# coro final: 4 vozes juntas
run(["ffmpeg", "-v", "error", "-y", "-i", TT("AT"), "-i", TT("AV"), "-i", TT("AK"), "-i", TT("AS"), "-filter_complex",
     "[0:a][1:a][2:a][3:a]amix=inputs=4:normalize=0,volume=0.8[a]", "-map", "[a]", "tts/ALL.mp3"])
parts = []
for name, lines in SCENES:
    src = f"v/{name}.mp4"; d = dur(src, "v")
    t, placed = 0.0, []
    for (ln, st, who, cap, big) in lines:
        s = t + float(st[1:]) if isinstance(st, str) else st
        e = s + adur(TT(ln)); placed.append((ln, s, e, who, cap, big)); t = e
    sd = max(d, t + 0.35); pad = sd - d
    overlay("BASE", None, None)
    inputs = ["-i", src, "-i", "ov/BASE.png"]
    chain = f"[0:v]{VF},tpad=stop_mode=clone:stop_duration={pad:.3f}[bb];[bb][1:v]overlay=0:0:enable='lt(t,{placed[0][1]:.2f})'[b0]"; last = "b0"
    for k, (ln, s, e, who, cap, big) in enumerate(placed):
        overlay(f"{name}{k}", cap, who, big=big)
        inputs += ["-i", f"ov/{name}{k}.png"]
        e2 = placed[k + 1][1] if k + 1 < len(placed) else sd + 1
        chain += f";[{last}][{k+2}:v]overlay=0:0:enable='between(t,{s:.2f},{e2:.2f})'[b{k+1}]"; last = f"b{k+1}"
    n0 = len(placed) + 2
    aud, labs = "", []
    for k, (ln, s, e, who, cap, big) in enumerate(placed):
        inputs += ["-i", TT(ln)]; ms = int(s * 1000)
        aud += f"[{n0+k}:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.6,adelay={ms}|{ms},apad=whole_dur={sd:.3f}[d{k}];"
        labs.append(f"[d{k}]")
    aud += "".join(labs) + f"amix=inputs={len(labs)}:normalize=0[dl];[dl]asplit[dm][sc];"
    aud += f"[0:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.55,apad=whole_dur={sd:.3f}[bg0];[bg0][sc]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=350[bg];"
    aud += "[bg][dm]amix=inputs=2:normalize=0[a]"
    out = f"seg/{name}.mp4"
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", chain + f";[{last}]format=yuv420p[v];" + aud,
         "-map", "[v]", "-map", "[a]", "-t", f"{sd:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", out])
    parts.append(out)
# rabo: último quadro limpo + pergunta
overlay("Q", None, None, hook_text="Qual o pior presente que você já ganhou no amigo secreto?", big="COMENTA AÍ!")
run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", "v/V5.mp4", "-frames:v", "1", "last.png"])
run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "2.8", "-i", "last.png", "-i", "ov/Q.png", "-f", "lavfi", "-t", "2.8", "-i", "anullsrc=r=44100:cl=stereo",
     "-filter_complex", f"[0:v]{VF}[b];[b][1:v]overlay=0:0,format=yuv420p[v]", "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "seg/tail.mp4"])
parts.append("seg/tail.mp4")
open("list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "body.mp4"])
T = adur("body.mp4")
run(["ffmpeg", "-v", "error", "-y", "-i", "body.mp4", "-stream_loop", "-1", "-i", M, "-filter_complex",
     f"[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.05,atrim=0:{T},afade=t=out:st={T-1.5}:d=1.5[mus];[0:a][mus]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "0:v", "-map", "[a]", "-t", f"{T:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "amigo_secreto_2d.mp4"])
print("ok", T)
