"""Mixa narração (segmentos) + música em loop com ducking, normaliza -14 LUFS e junta ao vídeo.
Uso: mix.py timing.json PASTA_FALAS musica.mp3 video.mp4 saida.mp4"""
import sys, json, subprocess, wave, numpy as np
tfile, LD, MUS, VID, OUT = sys.argv[1:6]
SR = 44100
def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32).reshape(-1, 2) / 32768
tim = json.load(open(tfile))["segments"]
total = sum(s["T"] for s in tim); N = int(total * SR)
voice = np.zeros((N, 2), np.float32); speech = np.zeros(N, bool); acc = 0.0
for i, s in enumerate(tim):
    c = load(f"{LD}/s_{i}.wav"); a = int((acc + s["voice_start"]) * SR); b = min(N, a + len(c))
    voice[a:b] += c[:b - a]; speech[a:b] = True; acc += s["T"]
m = load(MUS); xf = int(1.0 * SR); r = np.linspace(0, 1, xf)[:, None]; music = m.copy()
while len(music) < N:  # loop com crossfade de 1 s
    music = np.concatenate([music[:-xf], music[-xf:] * (1 - r) + m[:xf] * r, m[xf:]])
music = music[:N]
duck = np.where(speech, 0.30, 0.75).astype(np.float32); hop = 441; env = duck[::hop]; out = np.empty_like(env); g = env[0]
for i, v in enumerate(env): g += (v - g) * (0.15 if v < g else 0.04); out[i] = g
duck = np.repeat(out, hop)[:N]; duck = np.pad(duck, (0, N - len(duck)), constant_values=duck[-1])
nrm = lambda x: x / (np.abs(x).max() + 1e-9)
mixd = nrm(music) * 0.45 * duck[:, None] + nrm(voice) * 0.95
fi, fo = int(0.5 * SR), int(1.2 * SR); mixd[:fi] *= np.linspace(0.3, 1, fi)[:, None]; mixd[-fo:] *= np.linspace(1, 0, fo)[:, None]
mixd = np.tanh(mixd * 1.1) / np.tanh(1.1); mixd = nrm(mixd) * 0.93
tmp = OUT + ".wav"; w = wave.open(tmp, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mixd * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", VID, "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR),
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT, round(total, 2), "s")
