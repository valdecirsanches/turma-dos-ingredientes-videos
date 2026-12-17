"""O Café Surpresa — 3D, comédia romântica muda com o casal Lúcia e Antônio."""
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

HOOK = "ELE ACORDOU CEDO PRA FAZER UMA SURPRESA..."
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


# Comédia muda (sem voz): 5 gags 2D do Veo, só efeitos. Rodar na pasta com v/A1..A5.mp4
def overlay(name, num=None, hook_text=HOOK, big=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    hook(d, hook_text)
    if num:
        cx, cy, r = 110, 330, 70
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 205, 40), outline=(20, 20, 20), width=8)
        d.text((cx, cy + 4), str(num), font=font(84, True), fill=(20, 20, 20), anchor="mm")
    if big:
        f = font(92, True)
        for i, l in enumerate(wrap(d, big, f, 960)):
            d.text((W / 2, 1200 + i * 106), l, font=f, fill=(255, 216, 77), anchor="mt", stroke_width=12, stroke_fill=(15, 10, 8))
    handle(d)
    im.save(f"ov/{name}.png")

VF = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},format=yuv420p"
CLIPS = ["M1", "M2", "M3", "M4", "M5"]
TRIM = {}   # ex.: {"A3": 7.2} para cortar fim estranho
parts = []
for i, name in enumerate(CLIPS, 1):
    src = f"v/{name}.mp4"; d = TRIM.get(name, dur(src, "v"))
    overlay(f"g{i}")
    out = f"seg/{name}.mp4"
    # selo do número entra com "pop" (escala) nos primeiros 0,35 s
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-loop", "1", "-i", f"ov/g{i}.png", "-filter_complex",
         f"[0:v]{VF}[b];[1:v]format=rgba[o];[b][o]overlay=0:0:shortest=1,format=yuv420p,fade=t=in:st=0:d=0.15[v];"
         f"[0:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.8[a]",
         "-map", "[v]", "-map", "[a]", "-t", f"{d:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", out])
    parts.append(out)
overlay("Q", hook_text="Isso é amor ou não é? Marca quem comeria a panqueca salgada por você!", big="AMOR DE VERDADE")
run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", f"v/{CLIPS[-1]}.mp4", "-frames:v", "1", "last.png"])
run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "3", "-i", "last.png", "-i", "ov/Q.png", "-f", "lavfi", "-t", "3", "-i", "anullsrc=r=44100:cl=stereo",
     "-filter_complex", f"[0:v]{VF}[b];[b][1:v]overlay=0:0,format=yuv420p[v]", "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "seg/tail.mp4"])
parts.append("seg/tail.mp4")
open("list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "body.mp4"])
T = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "body.mp4"]))
run(["ffmpeg", "-v", "error", "-y", "-i", "body.mp4", "-stream_loop", "-1", "-i", M, "-filter_complex",
     f"[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.05,atrim=0:{T},afade=t=out:st={T-1.5}:d=1.5[mus];[0:a][mus]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "0:v", "-map", "[a]", "-t", f"{T:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "cafe_surpresa.mp4"])
print("ok", T)
