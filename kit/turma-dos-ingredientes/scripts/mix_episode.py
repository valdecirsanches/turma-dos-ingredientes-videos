"""Mixa vozes + música (estendida sem costura) + efeitos e normaliza para -14 LUFS.
Uso: mix_episode.py EPISODIO.py timing.json PASTA_FALAS saida.wav"""
import sys, os, json, subprocess, numpy as np, wave, math
ep, tfile, LD, OUT = sys.argv[1:5]
HERE = os.path.dirname(os.path.abspath(__file__)); AS = os.path.join(HERE, "..", "assets")
SR = 44100
ns = {"math": math}; exec(compile(open(ep, encoding="utf-8").read(), ep, "exec"), ns)
ORDER = ns["ORDER"]; tim = json.load(open(tfile)); M = json.load(open(os.path.join(AS, "music.json")))

def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32).reshape(-1, 2) / 32768

starts, acc = {}, 0.0
for n in ORDER: starts[n] = acc; acc += tim[n]["T"]
N = int(round(acc * SR))
def Ln(n, i):
    l = tim[n]["lines"][i]; s = starts[n] + l["start"]; return s, l["dur"], s + l["dur"]

# music with seamless jump-backs
m = load(os.path.join(AS, M["file"]))
segs, pos = [], 0.0
P, B = M["phrase"], M["bar"]
for _ in range(tim["_music"]["phrases"]): segs.append((pos, P["at"])); pos = P["at"] - P["len"]
for _ in range(tim["_music"]["bars"]): segs.append((pos, B["at"])); pos = B["at"] - B["len"]
segs.append((pos, M["base"]))
xf = int(0.05 * SR); ramp = np.linspace(0, 1, xf)[:, None]; music = None
for a, b in segs:
    p = m[int(a * SR):int(b * SR)]
    music = p if music is None else np.concatenate([music[:-xf], music[-xf:] * (1 - ramp) + p[:xf] * ramp, p[xf:]])
music = music[:N] if len(music) >= N else np.pad(music, ((0, N - len(music)), (0, 0)))
_fo = min(N, int(1.2 * SR)); music[N - _fo:] *= np.linspace(1, 0, _fo)[:, None]   # fade-out no fim

voice = np.zeros((N, 2), np.float32); sfx = np.zeros((N, 2), np.float32); speech = np.zeros(N, bool)
def place(buf, clip, t, gain=1.0):
    i = max(0, int(t * SR)); j = min(N, i + len(clip))
    if j > i: buf[i:j] += clip[:j - i] * gain
for n in ORDER:
    for l in tim[n]["lines"]:
        clip = load(os.path.join(LD, f"{l['who']}_{l['k']}.wav")); t0 = starts[n] + l["start"]
        place(voice, clip, t0); speech[int(t0 * SR):int(t0 * SR) + len(clip)] = True

cache = {}
def S(name):
    if name not in cache:
        p = name if os.path.exists(name) else os.path.join(AS, name + ".mp3")
        cache[name] = load(p)
    return cache[name]
for e in ns["sfx_events"](Ln, starts, {n: tim[n]["T"] for n in ORDER}):
    clip, kind, g = S(e["sfx"]), e.get("kind", "at"), e.get("gain", 0.6)
    if kind == "peak":
        place(sfx, clip, e["t"] - int(np.argmax(np.abs(clip).sum(1))) / SR, g)
    elif kind == "bed":
        L = int(e["dur"] * SR); bed = clip; k = int(0.5 * SR); r = np.linspace(0, 1, k)[:, None]
        while len(bed) < L: bed = np.concatenate([bed[:-k], bed[-k:] * (1 - r) + clip[:k] * r, clip[k:]])
        bed = bed[:L].copy(); f1, f2 = int(0.3 * SR), int(0.5 * SR)
        bed[:f1] *= np.linspace(0, 1, f1)[:, None]; bed[-f2:] *= np.linspace(1, 0, f2)[:, None]
        place(sfx, bed, e["t"], g)
    else:
        c = clip[:int(e["maxlen"] * SR)] if "maxlen" in e else clip
        place(sfx, c, e["t"], g)

duck = np.where(speech, 0.42, 1.0).astype(np.float32); hop = 441; env = duck[::hop]; out = np.empty_like(env); gg = 1.0
for i, v in enumerate(env): gg += (v - gg) * (0.12 if v < gg else 0.03); out[i] = gg
duck = np.repeat(out, hop)[:N]
if len(duck) < N: duck = np.pad(duck, (0, N - len(duck)), constant_values=duck[-1])
def norm(x, pk):
    p = np.abs(x).max(); return x / p * pk if p > 0 else x
mix = norm(music, 1.0) * 0.40 * duck[:, None] + norm(voice, 1.0) * 0.95 + sfx
fo = int(0.3 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix * 1.1) / np.tanh(1.1); mix = norm(mix, 0.93)
tmp = OUT + ".raw.wav"
w = wave.open(tmp, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), OUT], check=True)
os.remove(tmp)
print(f"mix ok: {acc:.2f}s -> {OUT}")
