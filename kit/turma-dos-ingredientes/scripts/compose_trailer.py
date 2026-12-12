"""Monta o "trailer de filme que não existe" — SOBREVIVENTE: VOO 12 HORAS.
Rodar na pasta de trabalho com v/A..D.mp4 (Veo, 8 s, sem fala) e narr.mp3 (narrador de trailer, ElevenLabs).
Formato: barras de cinema, gancho na barra de cima, legenda da narração, cartela final com título."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
BAR = 250
os.makedirs("seg", exist_ok=True); os.makedirs("ov", exist_ok=True)
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FB = next((p for p in ["/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf",
                       "/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf"] if os.path.exists(p)), F)
SERIF = next((p for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"] if os.path.exists(p)), FB)
def run(a): subprocess.run(a, check=True)
def font(s, b=False, path=None): return ImageFont.truetype(path or (FB if b else F), s)
def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur: out.append(cur); cur = w
        else: cur = t
    return out + [cur]

HOOK = "Se a vida real fosse trailer de cinema..."
# (início no vídeo final, trecho da narração em narr.mp3: ini, fim, legenda)
NARR = [(1.0, 0.30, 5.80, "Doze horas. Onze mil metros de altura. Nada além do oceano."),
        (10.0, 5.95, 9.00, "E um menino... com 1% de bateria."),
        (16.0, 9.15, 12.60, "Sem tablet. Sem Wi-Fi. Só coragem."),
        (23.3, 12.68, 17.95, "Ele vai enfrentar o maior desafio da sua vida... o último pacote de biscoito."),
        (31.3, 18.05, 21.0, None)]
TITLE_DUR = 4.5

def frame():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, BAR], fill=(0, 0, 0, 255)); d.rectangle([0, H - BAR, W, H], fill=(0, 0, 0, 255))
    f = font(52, True)
    for i, l in enumerate(wrap(d, HOOK, f, 960)):
        d.text((W / 2, 95 + i * 66), l, font=f, fill="white", anchor="mt")
    d.text((W / 2, H - BAR / 2), "@focusanimation1124", font=font(40, True), fill=(200, 200, 200), anchor="mm")
    im.save("ov/frame.png")

def sub(i, text):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font(54, True); lines = wrap(d, text.upper(), f, 940); lh = 68
    y0 = H - BAR - 60 - lh * len(lines)
    for k, l in enumerate(lines):
        d.text((W / 2, y0 + k * lh), l, font=f, fill=(255, 230, 0), anchor="mt", stroke_width=9, stroke_fill=(10, 10, 10))
    im.save(f"ov/s{i}.png")

def title_card():
    im = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W / 2, 760), "SOBREVIVENTE", font=font(96, path=SERIF), fill=(232, 190, 90), anchor="mm")
    d.line([(190, 850), (W - 190, 850)], fill=(232, 190, 90), width=4)
    d.text((W / 2, 930), "VOO 12 HORAS", font=font(80, path=SERIF), fill="white", anchor="mm")
    d.text((W / 2, 1060), "EM BREVE NA POLTRONA 32B", font=font(40, True), fill=(170, 170, 170), anchor="mm")
    im.save("ov/title.png")

def question():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W / 2, 1300), "Qual foi o seu voo mais longo?", font=font(54, True), fill="white", anchor="mm")
    d.text((W / 2, 1400), "COMENTA AÍ!", font=font(84, True), fill=(255, 216, 77), anchor="mm", stroke_width=10, stroke_fill=(15, 10, 8))
    im.save("ov/q.png")

frame(); title_card(); question()
for i, n in enumerate(NARR):
    if n[3]: sub(i, n[3])

VF = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},format=yuv420p"
for n in "ABCD":
    ss = ["-ss", "1.0"] if n == "A" else []  # 1º segundo do Veo tinha letreiro no avião
    run(["ffmpeg", "-v", "error", "-y", *ss, "-i", f"v/{n}.mp4", "-vf", VF, "-af", "aresample=48000,volume=0.75",
         "-ac", "2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-b:a", "192k", f"seg/{n}.mp4"])
# cartela final: fundo preto + "boom" grave
run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", str(TITLE_DUR), "-i", "ov/title.png",
     "-f", "lavfi", "-t", str(TITLE_DUR), "-i", "sine=frequency=48:sample_rate=48000",
     "-vf", f"fps={FPS},format=yuv420p,fade=t=in:st=0:d=0.25",
     "-af", f"volume=6,afade=t=out:st=0.2:d=2.2,aformat=channel_layouts=stereo",
     "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-shortest", "seg/T.mp4"])
with open("seg/list.txt", "w") as fh:
    for n in "ABCDT": fh.write(f"file '{n}.mp4'\n")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "seg/list.txt", "-c", "copy", "body.mp4"])
T = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "body.mp4"]))

# vídeo: barras + legendas por intervalo + pergunta na cartela
inputs = ["-i", "body.mp4", "-i", "narr.mp3", "-i", "ov/frame.png", "-i", "ov/q.png"]
subs = [(i, n) for i, n in enumerate(NARR) if n[3]]
for i, _ in subs: inputs += ["-i", f"ov/s{i}.png"]
fc = "[0:v][2:v]overlay=0:0[v0];"
last = "v0"
for k, (i, n) in enumerate(subs):
    t0 = n[0]; t1 = t0 + (n[2] - n[1]) + 0.4
    fc += f"[{last}][{4 + k}:v]overlay=0:0:enable='between(t,{t0:.2f},{t1:.2f})'[v{k + 1}];"; last = f"v{k + 1}"
fc += f"[{last}][3:v]overlay=0:0:enable='gte(t,{T - TITLE_DUR + 1.6:.2f})'[vout];"
# áudio: narração recortada e posicionada; trilha do Veo abaixa quando o narrador fala
na = []
for k, n in enumerate(NARR):
    ms = int(n[0] * 1000)
    fc += f"[1:a]atrim={n[1]}:{n[2]},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume=1.7,adelay={ms}|{ms}[n{k}];"
    na.append(f"[n{k}]")
fc += "".join(na) + f"amix=inputs={len(na)}:normalize=0,apad=whole_dur={T}[narr];"
fc += "[narr]asplit[nm][sc];[0:a][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[bg];"
fc += "[bg][nm]amix=inputs=2:normalize=0,alimiter=limit=0.95[aout]"
run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
     "-t", str(T), "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k",
     "-movflags", "+faststart", "trailer_voo_12_horas.mp4"])
print("ok", T)
