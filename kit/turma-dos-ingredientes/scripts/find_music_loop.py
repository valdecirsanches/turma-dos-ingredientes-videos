"""Find a seamless jump-back point in a music track to lengthen it by ~D seconds.
Usage: extend_music.py in.mp3 Dmin Dmax  -> prints best (a, d) : play [0,a) then jump to a-d."""
import sys, subprocess, numpy as np
from scipy.signal import stft

SR = 22050
src, dmin, dmax = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                     capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
f, t, Z = stft(x, SR, nperseg=2048, noverlap=2048 - 220)  # ~10 ms hop
M = np.log1p(np.abs(Z) * 50)
fps = 1 / (t[1] - t[0])
flux = np.maximum(0, np.diff(M, axis=1)).sum(0); flux = (flux - flux.mean()) / flux.std()
# chroma-ish: fold bins into 12 pitch classes
freqs = f[1:]; pc = np.round(12 * np.log2(freqs / 440)) % 12
C = np.stack([M[1:][pc == k].sum(0) for k in range(12)]); C /= np.linalg.norm(C, axis=0) + 1e-9
best = None
W = int(3 * fps)
for a in np.arange(22, 44, 0.02):
    ia = int(a * fps)
    for d in np.arange(dmin, dmax, 0.02):
        ib = int((a - d) * fps)
        fa, fb = flux[ia - W:ia + W], flux[ib - W:ib + W]
        s1 = float(np.dot(fa, fb) / len(fa))
        s2 = float((C[:, ia - W:ia + W] * C[:, ib - W:ib + W]).sum(0).mean())
        s = s1 + 2 * s2
        if best is None or s > best[0]: best = (s, a, d)
print(f"{best[1]:.3f} {best[2]:.3f} score={best[0]:.3f}")
