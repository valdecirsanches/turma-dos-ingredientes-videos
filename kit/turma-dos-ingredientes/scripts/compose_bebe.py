"""Monta o vídeo realista "Bebê dá lição de moral no vovô" (rodar dentro da pasta de trabalho com v/L1..L5.mp4 e latido.wav)."""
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

HOOK = "O bebê deu uma LIÇÃO DE MORAL no vovô!"
COL = {"VOVÔ": (196, 120, 40, 255), "BEBÊ": (47, 111, 214, 255)}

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
SEGS = [
    ("L1", "VOVÔ", "Ô meu netinho... dá um pedacinho do biscoito pro vovô?"),
    ("L2", "BEBÊ", "Vovô... senta aí que nós precisamos conversar. O doutor falou: NADA de açúcar pro senhor!"),
    ("L3", "VOVÔ", "Mas é só um pedacinho!"),
    ("L4", "BEBÊ", "Foi o que o senhor disse do pudim... da pizza... e do bolo da vovó. E o Totó viu tudo!"),
    ("L5", "VOVÔ", "Esse menino vai ser advogado!"),
]
parts = []
for i, (name, who, cap) in enumerate(SEGS):
    src = f"v/{name}.mp4"; ad = dur(src)
    out = f"seg/{i:02d}_{name}.mp4"
    if name == "L5":
        # fala até ~3.4 s, depois as gargalhadas com a pergunta final grande
        overlay("L5a", cap, who)
        overlay("L5b", None, None, "Quem é o vovô do biscoito da sua família?", big="MARCA ELE AQUI!")
        run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", "ov/L5a.png", "-i", "ov/L5b.png", "-t", f"{ad + 0.1:.3f}", "-filter_complex",
             f"[0:v]{VF},tpad=stop_mode=clone:stop_duration=0.6[b];[b][1:v]overlay=0:0:enable='lt(t,3.5)'[c];[c][2:v]overlay=0:0:enable='gte(t,3.5)',format=yuv420p[v];"
             f"[0:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.5,apad[a]",
             "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", out])
    else:
        overlay(name, cap, who)
        extra = ""
        inputs = ["-i", src, "-i", f"ov/{name}.png"]
        if name == "L4":   # latido do Totó logo depois de "viu tudo!"
            inputs += ["-i", "latido.wav"]
            extra = f"[2:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.9,adelay={int(ad*1000)-150}|{int(ad*1000)-150}[k];"
        tail = 0.55 if name == "L4" else 0.12
        amix = "[a0][k]amix=inputs=2:duration=longest:normalize=0[a]" if name == "L4" else "[a0]anull[a]"
        run(["ffmpeg", "-v", "error", "-y", *inputs, "-t", f"{ad + tail:.3f}", "-filter_complex",
             f"[0:v]{VF},tpad=stop_mode=clone:stop_duration=1[b];[b][1:v]overlay=0:0,format=yuv420p[v];"
             f"[0:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.5,apad[a0];{extra}{amix}",
             "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", out])
    parts.append(out)

open("list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
     "-c:a", "aac", "-b:a", "192k", "body.mp4"])
T = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "body.mp4"]))
run(["ffmpeg", "-v", "error", "-y", "-i", "body.mp4", "-stream_loop", "-1", "-i", M, "-filter_complex",
     f"[1:a]volume=0.10,atrim=0:{T:.3f},afade=t=out:st={T - 1.5:.3f}:d=1.5[m];[0:a][m]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "bebe_vovo.mp4"])
print("ok", T)
