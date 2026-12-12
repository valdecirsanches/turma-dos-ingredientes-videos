"""Monta o vídeo realista do casal Valdo & Cida (briga do ar-condicionado)."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
os.makedirs("seg", exist_ok=True); os.makedirs("ov", exist_ok=True)
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FB = next((p for p in ["/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf",
                       "/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf"] if os.path.exists(p)), F)
def run(a): subprocess.run(a, check=True)
def font(s, b=False): return ImageFont.truetype(FB if b else F, s)
def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur: out.append(cur); cur = w
        else: cur = t
    return out + [cur]

BANNER = "17°C OU 25°C NA HORA DE DORMIR?"
COL = {"VALDO": (47, 111, 214, 255), "CIDA": (214, 69, 140, 255)}

def banner(d):
    d.rounded_rectangle([30, 50, W - 30, 160], radius=28, fill=(255, 216, 77, 255), outline=(30, 60, 140, 255), width=7)
    d.text((W / 2, 106), BANNER, font=font(54, True), fill=(30, 60, 140), anchor="mm")

def handle(d, y=None):
    y = y or H - 230
    d.rounded_rectangle([W / 2 - 250, y - 30, W / 2 + 250, y + 30], radius=30, fill=(0, 0, 0, 150))
    d.text((W / 2, y), "@focusanimation1124", font=font(40, True), fill="white", anchor="mm")

def overlay(name, caption=None, who=None, badge=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    banner(d)
    if badge:
        f = font(58, True); tw = d.textlength(badge, font=f) + 70
        d.rounded_rectangle([W / 2 - tw / 2, 230, W / 2 + tw / 2, 330], radius=50, fill=(224, 50, 43, 240), outline=(255, 255, 255, 255), width=6)
        d.text((W / 2, 280), badge, font=f, fill="white", anchor="mm")
    if caption:
        f = font(56, True); lines = wrap(d, caption, f, 920); lh = 70
        y0 = H - 380 - lh * len(lines)
        if who:
            tw = d.textlength(who, font=font(38, True)) + 50
            d.rounded_rectangle([W / 2 - tw / 2, y0 - 66, W / 2 + tw / 2, y0 - 8], radius=29, fill=COL[who])
            d.text((W / 2, y0 - 37), who, font=font(38, True), fill="white", anchor="mm")
        for i, l in enumerate(lines):
            d.text((W / 2, y0 + i * lh), l, font=f, fill="white", anchor="mt", stroke_width=9, stroke_fill=(15, 10, 8))
    handle(d)
    im.save(f"ov/{name}.png")

VF = f"scale={W}:-2:flags=lanczos,crop={W}:{H},fps={FPS},format=yuv420p"
SEGS = [
    ("V1", "CIDA", "VALDO! Esse ar-condicionado tá no DEZESSETE de novo?!", None),
    ("V2", "VALDO", "Dezessete é o clima perfeito, Cida! Eu tô DERRETENDO aqui!", None),
    ("V3", "CIDA", "Perfeito pra pinguim! Eu tô vendo a fumacinha da minha respiração, Valdo!", None),
    ("V4", "VALDO", "E eu tô vendo o meu suor virar piscina!", None),
    ("A1", None, None, "GUERRA PELA COBERTA!"),
    ("V5", "VALDO", "Pronto... ela virou um burrito. E eu fiquei sem coberta.", None),
    ("V6", "CIDA", "Mas eu te amo, viu, amor? ... Só não encosta no controle.", None),
    ("V7", "VALDO", "Casal que se ama briga pela temperatura! Comenta aí: 17 ou 25?", None),
]
parts = []
for i, (name, who, cap, badge) in enumerate(SEGS):
    overlay(name, cap, who, badge)
    out = f"seg/{i:02d}_{name}.mp4"
    if name.startswith("V"):
        ad = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=duration", "-of", "csv=p=0", f"v/{name}.mp4"]))
        run(["ffmpeg", "-v", "error", "-y", "-i", f"v/{name}.mp4", "-i", f"ov/{name}.png", "-t", f"{ad + 0.15:.3f}", "-filter_complex",
             f"[0:v]{VF},tpad=stop_mode=clone:stop_duration=0.6[b];[b][1:v]overlay=0:0,format=yuv420p[v];"
             f"[0:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.6,apad[a]",
             "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", out])
    else:   # cena de ação: sem fala, efeitos de puxão
        dur = 5.6
        run(["ffmpeg", "-v", "error", "-y", "-i", f"v/{name}.mp4", "-i", f"ov/{name}.png", "-i", "sfx_pull.wav", "-filter_complex",
             f"[0:v]{VF},trim=0:{dur},setpts=PTS-STARTPTS[b];[b][1:v]overlay=0:0,format=yuv420p[v];[2:a]aresample=44100,aformat=channel_layouts=stereo,apad,atrim=0:{dur}[a]",
             "-map", "[v]", "-map", "[a]", "-t", f"{dur}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", out])
    parts.append(out)

# cartão final de votação sobre o último quadro desfocado
run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.2", "-i", "v/A1.mp4", "-frames:v", "1", "ov/last.png"])
bg = Image.open("ov/last.png").convert("RGB")
bw, bh = bg.size; s = max(W / bw, H / bh); bg = bg.resize((int(bw * s) + 1, int(bh * s) + 1)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(10))
bg = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.35).convert("RGBA")
d = ImageDraw.Draw(bg); banner(d)
d.text((W / 2, 420), "E NA SUA CASA?", font=font(96, True), fill="white", anchor="mm", stroke_width=10, stroke_fill=(15, 10, 8))
for x, label, sub, col in ((290, "TIME 17°C", "DERRETENDO", (47, 111, 214, 255)), (790, "TIME 25°C", "CONGELANDO", (214, 69, 140, 255))):
    d.rounded_rectangle([x - 230, 620, x + 230, 980], radius=50, fill=col, outline=(255, 255, 255, 255), width=8)
    d.text((x, 760), label, font=font(76, True), fill="white", anchor="mm")
    d.text((x, 880), sub, font=font(40, True), fill=(255, 255, 255, 230), anchor="mm")
d.text((W / 2, 1160), "VOTA NOS COMENTÁRIOS!", font=font(70, True), fill=(255, 216, 77), anchor="mm", stroke_width=10, stroke_fill=(15, 10, 8))
d.text((W / 2, 1290), "Segue o canal pra ver a próxima briga!", font=font(48, True), fill="white", anchor="mm", stroke_width=7, stroke_fill=(15, 10, 8))
handle(d, 1420)
bg.save("ov/vote.png")
run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", "ov/vote.png", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex",
     f"[0:v]scale={W}:{H},zoompan=z='1+0.0006*on':d=1:s={W}x{H}:fps={FPS},format=yuv420p[v]", "-map", "[v]", "-map", "1:a",
     "-t", "4", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "seg/99_vote.mp4"])
parts.append("seg/99_vote.mp4")
open("list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
     "-c:a", "aac", "-b:a", "192k", "body.mp4"])
T = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "body.mp4"]))
M = "/home/claude/turma-dos-ingredientes-videos/kit/turma-dos-ingredientes/assets/music.mp3"
run(["ffmpeg", "-v", "error", "-y", "-i", "body.mp4", "-stream_loop", "-1", "-i", M, "-filter_complex",
     f"[1:a]volume=0.11,atrim=0:{T:.3f},afade=t=out:st={T - 1.5:.3f}:d=1.5[m];[0:a][m]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "casal_ar.mp4"])
print("ok", T)
