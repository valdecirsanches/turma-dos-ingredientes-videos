"""Monta 'Bolinho de arroz da Tia Zezé' (realista) a partir dos clipes do ElevenLabs.
Flow C34NYyfZMb1UwmC78lEI (nós B-*). Rode na pasta com v/L*.mp4, v/A*.mp4, n/narr_0..4.wav (split_lines), k/vo.mp3.
Final: prato LIMPO (sem receita por cima); a receita escrita vai num cartão próprio (fundo liso) e na descrição."""
import subprocess, os, glob
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
os.makedirs("seg", exist_ok=True); os.makedirs("ov", exist_ok=True)
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FB = (glob.glob("/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf") + glob.glob("/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf") + [F])[0]
BANNER = "BOLINHO DE ARROZ SEM FRITURA!"
def run(a): subprocess.run(a, check=True)
def font(s, b=False): return ImageFont.truetype(FB if b else F, s)
def dur(p, a=False):
    return float(subprocess.check_output(["ffprobe", "-v", "error"] + (["-select_streams", "a", "-show_entries", "stream=duration"] if a else ["-show_entries", "format=duration"]) + ["-of", "csv=p=0", p]))

def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur: out.append(cur); cur = w
        else: cur = t
    return out + [cur]

def box_text(d, text, y, size, fill, fg=(255, 255, 255), outline=None, maxw=920, bold=True, pad=26):
    f = font(size, bold); lines = wrap(d, text, f, maxw); lh = int(size * 1.22)
    bw = max(d.textlength(l, font=f) for l in lines) + pad * 2; bh = lh * len(lines) + pad * 1.2
    x0 = (W - bw) / 2
    d.rounded_rectangle([x0, y, x0 + bw, y + bh], radius=30, fill=fill, outline=outline, width=6 if outline else 0)
    for i, l in enumerate(lines):
        d.text((W / 2, y + pad * 0.6 + i * lh), l, font=f, fill=fg, anchor="mt")
    return y + bh

def banner(d):
    d.rounded_rectangle([40, 50, W - 40, 160], radius=26, fill=(255, 216, 77, 255), outline=(217, 58, 50, 255), width=7)
    d.text((W / 2, 106), BANNER, font=font(56, True), fill=(217, 58, 50), anchor="mm")

def seal(d):
    d.rounded_rectangle([W / 2 - 250, H - 250, W / 2 + 250, H - 190], radius=30, fill=(0, 0, 0, 150))
    d.text((W / 2, H - 220), "@focusanimation1124", font=font(40, True), fill="white", anchor="mm")

def overlay(name, caption=None, who=None, step=None, card=None, end=False):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    banner(d)
    if step:
        d.rounded_rectangle([W / 2 - 120, 200, W / 2 + 120, 262], radius=30, fill=(47, 143, 91, 255))
        d.text((W / 2, 232), step[0], font=font(38, True), fill="white", anchor="mm")
        box_text(d, step[1], 280, 50, (255, 255, 255, 240), fg=(59, 36, 24), outline=(59, 36, 24, 255))
    if card:
        box_text(d, "RECEITA PRONTA!", 200, 80, (217, 58, 50, 245))
    if caption:
        f = font(54, True); lines = wrap(d, caption, f, 900); lh = 68
        y0 = H - 360 - lh * len(lines)
        if who:
            col = (217, 58, 50, 255) if who == "TIA ZEZÉ" else (47, 111, 181, 255)
            tw = d.textlength(who, font=font(36, True)) + 44
            d.rounded_rectangle([W / 2 - tw / 2, y0 - 62, W / 2 + tw / 2, y0 - 8], radius=27, fill=col)
            d.text((W / 2, y0 - 35), who, font=font(36, True), fill="white", anchor="mm")
        for i, l in enumerate(lines):
            d.text((W / 2, y0 + i * lh), l, font=f, fill="white", anchor="mt", stroke_width=8, stroke_fill=(20, 12, 8))
    if end:
        box_text(d, "Segue o canal, que sempre temos receitas novas!", 200, 50, (255, 216, 77, 245), fg=(59, 36, 24))
    seal(d)
    im.save(f"ov/{name}.png")

Z, J = "TIA ZEZÉ", "JUNINHO"
SEGS = [
    ("L1", dict(cap="Ô LÁ EM CASA! Sobrou arroz? Então hoje tem BOLINHO!", who=Z)),
    ("L2", dict(cap="BOLINHO DE ARROZ?! Tia, eu vou chorar de felicidade!", who=J)),
    ("L3", dict(cap="E sem fritura! Na airfryer! Segredo de família, hein!", who=Z)),
    ("L4", dict(cap="Sem fritura?! Ninguém me ama nessa família!", who=J)),
    ("A1", dict(n=0, step=("PASSO 1", "Amasse 2 xícaras de arroz cozido com 1 ovo"))),
    ("A2", dict(n=1, vo=True, step=("PASSO 2", "1 cenoura pequena ralada + 3 colheres (sopa) de parmesão + 3 de farinha de aveia + salsinha e sal"))),
    ("L5", dict(cap="JUNINHO! Comeu o queijo ralado?! Vou contar até três!", who=Z)),
    ("A3", dict(n=2, step=("PASSO 3", "Modele os bolinhos com 2 colheres e pincele um fio de azeite"))),
    ("A4", dict(n=3, step=("PASSO 4", "Airfryer preaquecida a 200 °C por 15 min, virando na metade"))),
    ("L6", dict(cap="Quinze minutos?! Vou ficar aqui vigiando essa airfryer!", who=J)),
    ("A5", dict(n=4, card=True)),
    ("L7", dict(cap="Hmmm! Crocante por fora, macio por dentro! Tia, te amo!", who=J)),
    ("L8", dict(cap="Bolinho de arroz da Tia Zezé! Segue o canal, que sempre temos receitas novas!", who=Z, end=True)),
]
VF = f"scale={W}:-2:flags=lanczos,crop={W}:{H},fps={FPS},format=yuv420p"
AF = "aresample=44100,aformat=channel_layouts=stereo"
parts = []
for i, (name, o) in enumerate(SEGS):
    overlay(name, o.get("cap"), o.get("who"), o.get("step"), o.get("card"), o.get("end"))
    out = f"seg/{i:02d}_{name}.mp4"
    if name.startswith("L"):
        ad = dur(f"v/{name}.mp4", a=True)
        run(["ffmpeg", "-v", "error", "-y", "-i", f"v/{name}.mp4", "-i", f"ov/{name}.png", "-t", f"{ad:.3f}", "-filter_complex",
             f"[0:v]{VF},tpad=stop_mode=clone:stop_duration=0.5[b];[b][1:v]overlay=0:0,format=yuv420p[v];[0:a]{AF},volume=1.6[a]",
             "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-t", f"{ad:.3f}", out])
    else:
        nw = f"n/narr_{o['n']}.wav"; nd = dur(nw)
        need = nd + 0.35
        if o.get("vo"): vod = dur("k/vo.mp3"); need = nd + 0.2 + vod + 0.3
        need = max(need, 4.5 if name == "A5" else 4.2)
        vd = dur(f"v/{name}.mp4")
        speed = min(1.3, max(1.0, need / vd))
        # vídeo: levemente desacelerado e, se ainda faltar, vai-e-volta (sem congelar)
        filt = (f"[0:v]setpts={speed:.4f}*PTS,{VF},split[f][r0];[r0]reverse[r];[f][r]concat=n=2:v=1:a=0,trim=0:{need:.3f},setpts=PTS-STARTPTS[b];"
                f"[b][1:v]overlay=0:0,format=yuv420p[v];[2:a]{AF},adelay=150|150,volume=1.5[n]")
        ins = ["-i", f"v/{name}.mp4", "-i", f"ov/{name}.png", "-i", nw]
        if o.get("vo"):
            ins += ["-i", "k/vo.mp3"]; ms = int((nd + 0.2) * 1000)
            filt += f";[3:a]{AF},adelay={ms}|{ms},volume=1.5[j];[n][j]amix=inputs=2:normalize=0[a0];[a0]apad,atrim=0:{need:.3f}[a]"
        else:
            filt += f";[n]apad,atrim=0:{need:.3f}[a]"
        run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", filt, "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-t", f"{need:.3f}", out])
    parts.append(out)

# ---- cartão com a receita escrita, em fundo liso (nada por cima do prato) ----
RECIPE_ING = ["2 xícaras de arroz cozido (sobra)", "1 ovo", "1 cenoura pequena ralada", "3 colheres (sopa) de parmesão ralado",
              "3 colheres (sopa) de farinha de aveia", "Salsinha, sal e 1 fio de azeite"]
RECIPE_STEPS = ["Amasse o arroz com o ovo.", "Junte cenoura, parmesão, aveia, salsinha e sal.",
                "Modele bolinhos com 2 colheres e pincele azeite.", "Airfryer preaquecida a 200 °C por 15 min, virando na metade.",
                "Sirva com molho de iogurte e salada."]
im = Image.new("RGB", (W, H), (255, 244, 222)); d = ImageDraw.Draw(im)
banner(d)
d.rounded_rectangle([50, 210, W - 50, H - 300], radius=40, fill=(255, 255, 255), outline=(59, 36, 24), width=6)
y = 250
def head(txt, col):
    global y
    tw = d.textlength(txt, font=font(42, True)) + 60
    d.rounded_rectangle([W / 2 - tw / 2, y, W / 2 + tw / 2, y + 66], radius=33, fill=col)
    d.text((W / 2, y + 33), txt, font=font(42, True), fill="white", anchor="mm"); y += 90
head("INGREDIENTES", (217, 58, 50))
for it in RECIPE_ING:
    d.ellipse([100, y + 12, 130, y + 42], fill=(242, 180, 60))
    d.text((150, y), it, font=font(42), fill=(59, 36, 24)); y += 66
y += 24; head("MODO DE PREPARO", (47, 143, 91))
for i, st in enumerate(RECIPE_STEPS):
    lines = wrap(d, st, font(42), 780)
    d.ellipse([92, y + 2, 144, y + 54], fill=(47, 143, 91)); d.text((118, y + 28), str(i + 1), font=font(36, True), fill="white", anchor="mm")
    for k, l in enumerate(lines): d.text((165, y + k * 56), l, font=font(42), fill=(59, 36, 24))
    y += 56 * len(lines) + 18
d2 = ImageDraw.Draw(im); seal(d2)
im.save("ov/receita.png")
run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", "ov/receita.png", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
     "-vf", f"fps={FPS},format=yuv420p", "-t", "7", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-shortest", "seg/99_receita.mp4"])
parts.append("seg/99_receita.mp4")
open("list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
     "-c:a", "aac", "-b:a", "192k", "body.mp4"])
T = dur("body.mp4")
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "music.mp3")
run(["ffmpeg", "-v", "error", "-y", "-i", "body.mp4", "-stream_loop", "-1", "-i", M, "-filter_complex",
     f"[1:a]volume=0.13,atrim=0:{T:.3f},afade=t=out:st={T - 1.5:.3f}:d=1.5[m];[0:a][m]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "zeze_bolinho.mp4"])
print("ok", T)
