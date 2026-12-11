"""Monta timing.json do episódio a partir das durações reais das falas e escolhe a duração final
para casar com a música (que só pode crescer em passos de 11,2 s e 1,6 s, ver assets/music.json).
Uso: build_timing.py EPISODIO.py PASTA_FALAS   (PASTA_FALAS='-' estima pela contagem de letras)"""
import sys, os, json, wave
ep, lines_dir = sys.argv[1], sys.argv[2]
ns = {}; exec(compile(open(ep, encoding="utf-8").read(), ep, "exec"), ns)
SCRIPT, ORDER, PAD = ns["SCRIPT"], ns["ORDER"], ns.get("PAD", 0.6)
M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "music.json")))

def dur(who, k, text):
    p = os.path.join(lines_dir, f"{who}_{k}.wav")
    if lines_dir != "-" and os.path.exists(p):
        w = wave.open(p); return w.getnframes() / w.getframerate()
    return 0.4 + 0.06 * len(text)

count, tim, total = {}, {}, 0.0
for n in ORDER:
    t, L = 0.0, []
    for who, text, gap in SCRIPT[n]:
        k = count.get(who, 0); count[who] = k + 1
        d = dur(who, k, text); start = t + gap
        L.append(dict(who=who, k=k, text=text, start=round(start, 3), dur=round(d, 3))); t = start + d
    tim[n] = dict(T=round((t + PAD) * 30) / 30, lines=L); total += tim[n]["T"]
# smallest music length >= video: base + a*phrase + b*bar
best = None
for a in range(0, 12):
    for b in range(0, 7):
        L = M["base"] + a * M["phrase"]["len"] + b * M["bar"]["len"]
        if L >= total and (best is None or L < best[0]): best = (L, a, b)
L, a, b = best
if ns.get("MUSIC_FIT", True):   # estica o final até a música fechar a frase
    tim["end"]["T"] = round((L - (total - tim["end"]["T"])) * 30) / 30
else:                           # vídeo curto (piadas): mantém a duração e a música sai em fade
    L, a, b = total, 0, 0
tim["_music"] = dict(phrases=a, bars=b, length=L)
json.dump(tim, open("timing.json", "w"), ensure_ascii=False, indent=1)
print({n: tim[n]["T"] for n in ORDER}, "| total", round(sum(tim[n]["T"] for n in ORDER), 2), "| music", round(L, 2), f"(+{a} frases, +{b} compassos)")
print("falas por personagem:", count)
