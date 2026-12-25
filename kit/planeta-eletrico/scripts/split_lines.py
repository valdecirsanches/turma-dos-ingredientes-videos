"""Split a multi-line TTS take into N lines by silence. Usage: split.py in.mp3 N outprefix"""
import sys, subprocess, numpy as np, wave

SR = 44100
src, N, pre = sys.argv[1], int(sys.argv[2]), sys.argv[3]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                     capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
hop = int(SR * 0.01)
rms = np.sqrt(np.convolve(x ** 2, np.ones(hop * 3) / (hop * 3), "same")[::hop])
db = 20 * np.log10(rms + 1e-9)
voiced = db > (db.max() - 38)
# segments of voiced frames
segs, i = [], 0
while i < len(voiced):
    if voiced[i]:
        j = i
        while j < len(voiced) and voiced[j]: j += 1
        segs.append([i, j]); i = j
    else:
        i += 1
# merge gaps shorter than 0.25 s, then merge smallest gaps until N segments
def merge(segs, k):
    segs[k] = [segs[k][0], segs[k + 1][1]]; del segs[k + 1]
k = 0
while k < len(segs) - 1:
    if segs[k + 1][0] - segs[k][1] < 25: merge(segs, k)
    else: k += 1
while len(segs) > N:
    gaps = [segs[k + 1][0] - segs[k][1] for k in range(len(segs) - 1)]
    merge(segs, int(np.argmin(gaps)))
assert len(segs) == N, f"{src}: got {len(segs)} segments"
for n, (a, b) in enumerate(segs):
    a = max(0, a * hop - int(0.04 * SR)); b = min(len(x), b * hop + int(0.08 * SR))
    y = x[a:b].copy(); f = int(0.01 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    w = wave.open(f"{pre}{n}.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
    print(f"{n}: {(b - a) / SR:.2f}s")
