"""Monta 'Nuggets da Tia Zezé' (realista) a partir dos clipes do ElevenLabs."""
import subprocess, os, glob
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
os.makedirs("seg", exist_ok=True); os.makedirs("ov", exist_ok=True)
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FB = (glob.glob("/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf") + glob.glob("/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf") + [F])[0]
def run(a): subprocess.run(a, check=True)
def font(s, b=False): return ImageFont.truetype(FB if b else F, s)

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

def overlay(name, caption=None, who=None, step=None, card=None, end=False):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # faixa enfática fixa no topo
    d.rounded_rectangle([40, 50, W - 40, 160], radius=26, fill=(255, 216, 77, 255), outline=(217, 58, 50, 255), width=7)
    d.text((W / 2, 106), "NUGGETS SEM FRITURA!", font=font(64, True), fill=(217, 58, 50), anchor="mm")
    if step:
        d.rounded_rectangle([W / 2 - 120, 200, W / 2 + 120, 262], radius=30, fill=(47, 143, 91, 255))
        d.text((W / 2, 232), step[0], font=font(38, True), fill="white", anchor="mm")
        box_text(d, step[1], 280, 50, (255, 255, 255, 240), fg=(59, 36, 24), outline=(59, 36, 24, 255))
    if card:
        y = box_text(d, "RECEITA PRONTA!", 300, 92, (217, 58, 50, 245))
        y = box_text(d, "Nuggets da Tia Zezé · para sua festa", y + 20, 50, (255, 255, 255, 240), fg=(59, 36, 24))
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
        box_text(d, "Segue o canal, que sempre temos receitas novas!", H - 760, 50, (255, 216, 77, 245), fg=(59, 36, 24))
    d.rounded_rectangle([W / 2 - 250, H - 250, W / 2 + 250, H - 190], radius=30, fill=(0, 0, 0, 150))
    d.text((W / 2, H - 220), "@focusanimation1124", font=font(40, True), fill="white", anchor="mm")
    im.save(f"ov/{name}.png")

N = [(0.0, 6.80), (8.44, 11.16), (12.45, 17.69), (18.96, 23.34), (24.36, 27.68)]
narr = lambda i: N[i]
SEGS = [  # nome, clipe, tipo, extras
    ("L1", dict(cap="Ô LÁ EM CASA! Hoje é dia de NUGGETS, minha gente!", who="TIA ZEZÉ")),
    ("L2", dict(cap="NUGGETS?! Tia, eu te amo! É de caixinha?", who="JUNINHO")),
    ("L3", dict(cap="Caixinha nada! É caseiro, na airfryer, sem fritura!", who="TIA ZEZÉ")),
    ("L4", dict(cap="Nugget saudável? Isso é PEGADINHA!", who="JUNINHO")),
    ("A1", dict(n=0, step=("PASSO 1", "500 g de peito de frango em cubos + 2 dentes de alho, suco de ½ limão e sal"))),
    ("A2", dict(n=1, vo=True, step=("PASSO 2", "Triture 1 xícara de flocos de milho sem açúcar"))),
    ("L5", dict(cap="Juninho, larga esse cereal, senão o chinelo voa!", who="TIA ZEZÉ")),
    ("A3", dict(n=2, step=("PASSO 3", "Passe no ovo batido e depois nos flocos"))),
    ("A4", dict(n=3, step=("PASSO 4", "Airfryer a 200 °C por 15 min, virando na metade"))),
    ("L6", dict(cap="Quinze minutos?! Vou fazer contagem regressiva! Dez, nove, oito...", who="JUNINHO")),
    ("A5", dict(n=4, card=True)),
    ("L7", dict(cap="Hmmm! Tia... é o melhor nugget da minha VIDA!", who="JUNINHO")),
    ("L8", dict(cap="Nuggets da Tia Zezé!", who="TIA ZEZÉ", end=True)),
]
VF = f"scale={W}:-2:flags=lanczos,crop={W}:{H},fps={FPS},format=yuv420p"
parts = []
for i, (name, o) in enumerate(SEGS):
    overlay(name, o.get("cap"), o.get("who"), o.get("step"), o.get("card"), o.get("end"))
    out = f"seg/{i:02d}_{name}.mp4"
    if name.startswith("L"):
        ad = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=duration", "-of", "csv=p=0", f"v/{name}.mp4"]))
        run(["ffmpeg", "-v", "error", "-y", "-i", f"v/{name}.mp4", "-i", f"ov/{name}.png", "-t", f"{ad:.3f}", "-filter_complex",
             f"[0:v]{VF},tpad=stop_mode=clone:stop_duration=0.5[b];[b][1:v]overlay=0:0,format=yuv420p[v];[0:a]aresample=44100,aformat=channel_layouts=stereo,volume=1.6[a]",
             "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-t", f"{ad:.3f}", out])
    else:
        a, b = N[o["n"]]; nd = b - a + 0.15
        need = nd + 0.35 if not o.get("vo") else (b - a) + 0.25 + 3.52 + 0.2
        need = max(need, 4.2)
        speed = max(1.0, need / 6.12)
        dur = need if name != "A5" else max(need, 4.8)
        filt = (f"[0:v]setpts={speed:.4f}*PTS,{VF},trim=0:{dur:.3f},setpts=PTS-STARTPTS[b];[b][1:v]overlay=0:0,format=yuv420p[v];"
                f"[2:a]atrim={a:.2f}:{b + 0.1:.2f},asetpts=PTS-STARTPTS,adelay=150|150,aresample=44100,aformat=channel_layouts=stereo,volume=1.5[n]")
        ins = ["-i", f"v/{name}.mp4", "-i", f"ov/{name}.png", "-i", "v/narr.mp3"]
        if o.get("vo"):
            ins += ["-i", "v/vo.mp3"]; ms = int(((b - a) + 0.35) * 1000)
            filt += f";[3:a]adelay={ms}|{ms},aresample=44100,aformat=channel_layouts=stereo,volume=1.5[j];[n][j]amix=inputs=2:normalize=0[a0];[a0]apad,atrim=0:{dur:.3f}[a]"
        else:
            filt += f";[n]apad,atrim=0:{dur:.3f}[a]"
        run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", filt, "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}", out])
    parts.append(out)

# ---- cartão final com a receita escrita (pedido do usuário) ----
RECIPE_ING = ["500 g de peito de frango em cubos", "2 dentes de alho amassados", "Suco de ½ limão e sal a gosto",
              "1 xícara de flocos de milho sem açúcar", "2 ovos batidos", "Iogurte natural para o molho"]
RECIPE_STEPS = ["Tempere o frango com alho, limão e sal.", "Triture os flocos de milho.",
                "Passe cada pedaço no ovo e depois nos flocos.", "Airfryer a 200 °C por 15 min, virando na metade.",
                "Sirva com o molho de iogurte."]
def recipe_png(path, title):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 50, W - 40, 160], radius=26, fill=(255, 216, 77, 255), outline=(217, 58, 50, 255), width=7)
    d.text((W / 2, 106), title, font=font(60, True), fill=(217, 58, 50), anchor="mm")
    d.rounded_rectangle([50, 210, W - 50, H - 540], radius=40, fill=(255, 255, 255, 238), outline=(59, 36, 24, 255), width=6)
    y = 250
    def head(txt, col):
        nonlocal y
        tw = d.textlength(txt, font=font(42, True)) + 60
        d.rounded_rectangle([W / 2 - tw / 2, y, W / 2 + tw / 2, y + 66], radius=33, fill=col)
        d.text((W / 2, y + 33), txt, font=font(42, True), fill="white", anchor="mm"); y += 90
    head("INGREDIENTES", (217, 58, 50))
    for it in RECIPE_ING:
        d.ellipse([100, y + 10, 130, y + 40], fill=(242, 180, 60))
        d.text((150, y), it, font=font(42), fill=(59, 36, 24)); y += 64
    y += 20; head("MODO DE PREPARO", (47, 143, 91))
    for i, st in enumerate(RECIPE_STEPS):
        lines = wrap(d, st, font(42), 780)
        d.ellipse([92, y + 2, 144, y + 54], fill=(47, 143, 91)); d.text((118, y + 28), str(i + 1), font=font(36, True), fill="white", anchor="mm")
        for k, l in enumerate(lines): d.text((165, y + k * 56), l, font=font(42), fill=(59, 36, 24))
        y += 56 * len(lines) + 16
    d.rounded_rectangle([W / 2 - 250, H - 250, W / 2 + 250, H - 190], radius=30, fill=(0, 0, 0, 150))
    d.text((W / 2, H - 220), "@focusanimation1124", font=font(40, True), fill="white", anchor="mm")
    im.save(path)
recipe_png("ov/receita.png", "NUGGETS SEM FRITURA!")
run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", "v/A5.mp4", "-frames:v", "1", "ov/prato.png"])
run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", "ov/prato.png", "-i", "ov/receita.png", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
     "-filter_complex", f"[0:v]scale={W}:-2,crop={W}:{H},zoompan=z='1+0.0008*on':d=1:s={W}x{H}:fps={FPS},gblur=sigma=6[b];[b][1:v]overlay=0:0,format=yuv420p[v]",
     "-map", "[v]", "-map", "2:a", "-t", "7", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "seg/99_receita.mp4"])
parts.append("seg/99_receita.mp4")
open("list.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
     "-c:a", "aac", "-b:a", "192k", "body.mp4"])
T = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "body.mp4"]))
M = "/home/claude/turma-dos-ingredientes-videos/kit/turma-dos-ingredientes/assets/music.mp3"
run(["ffmpeg", "-v", "error", "-y", "-i", "body.mp4", "-stream_loop", "-1", "-i", M, "-filter_complex",
     f"[1:a]volume=0.13,atrim=0:{T:.3f},afade=t=out:st={T - 1.5:.3f}:d=1.5[m];[0:a][m]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "zeze_nuggets.mp4"])
print("ok", T)
