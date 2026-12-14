"""Soundtrack for the steam locomotive scene: exhaust chuffs, rail clicks, rumble and a whistle at 6.25 s.
Timings use the same motion formula as index.html (dist(t) = V0*t + ACC*t^2/2), so the chuffs land on the smoke puffs.
    python3 make_sound.py sound.wav
"""
import sys
import wave
import numpy as np

SR, DUR, WHISTLE = 44100, 12.0, 6.25
V0, ACC, R_DRIVE = 4.0, 0.25, 0.55
CHUFF = 2 * np.pi * R_DRIVE / 4
JOINT = 12.5                                   # rail length between joints (m)
AXLES = [2.5, 2.95, 1.35, 0.15, -1.05, -3.05, -4.65]  # axle x positions on the engine and tender
rng = np.random.default_rng(7)
n = int(SR * DUR)
t = np.arange(n) / SR
out = np.zeros(n)


def dist(x):
    return V0 * x + 0.5 * ACC * x * x


def time_at(d):
    return (-V0 + np.sqrt(V0 * V0 + 2 * ACC * d)) / ACC


def lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - a) * v + a * acc; y[i] = acc
    return y


def place(buf, start, gain=1.0):
    i = int(start * SR)
    if i >= n or i + len(buf) <= 0:
        return
    j0 = max(0, -i); j1 = min(len(buf), n - i)
    out[i + j0:i + j1] += buf[j0:j1] * gain


# exhaust chuffs: band-limited noise burst, every fourth beat a little stronger
noise = rng.standard_normal(int(0.35 * SR))
body = lowpass(noise, 900) - lowpass(noise, 120)
env_t = np.arange(len(noise)) / SR
chuff = body * np.minimum(env_t / 0.006, 1) * np.exp(-env_t / 0.07)
chuff /= np.abs(chuff).max()
k = 0
while True:
    ts = time_at(k * CHUFF)
    if ts >= DUR:
        break
    jitter = 0.9 + 0.2 * rng.random()
    place(chuff * jitter, ts, 0.55 if k % 4 == 0 else 0.4)
    k += 1

# rail joints: each axle clicks over each joint (a short metallic knock)
ct = np.arange(int(0.08 * SR)) / SR
click = (np.sin(2 * np.pi * 1800 * ct) * 0.4 + rng.standard_normal(len(ct)) * 0.6) * np.exp(-ct / 0.012)
click = lowpass(click, 4000)
click /= np.abs(click).max()
for x in AXLES:
    j = 0
    while True:
        d = j * JOINT - x
        if d > dist(DUR):
            break
        if d >= 0:
            place(click, time_at(d), 0.22)
        j += 1

# rumble: low noise that grows with speed
rum = lowpass(lowpass(rng.standard_normal(n), 140), 140)
rum /= np.abs(rum).max()
out += rum * (0.25 + 0.015 * (V0 + ACC * t))

# whistle: three-note chord with breath noise, a small pitch scoop at the start
wt0, wlen = WHISTLE, 1.35
mask = (t >= wt0) & (t < wt0 + wlen + 0.4)
tw = t[mask] - wt0
scoop = 1 - 0.04 * np.exp(-tw / 0.08)
env = np.minimum(tw / 0.06, 1) * np.where(tw < wlen, 1.0, np.exp(-(tw - wlen) / 0.12))
whistle = np.zeros_like(tw)
for f, g in ((392.0, 1.0), (494.0, 0.8), (587.0, 0.7)):
    ph = 2 * np.pi * np.cumsum(f * scoop) / SR
    whistle += g * (np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.1 * np.sin(3 * ph))
breath = lowpass(rng.standard_normal(len(tw)), 3000)
whistle = whistle / 2.5 + breath * 0.25
out[mask] += whistle * env * 0.45

# fades to match the picture
out *= np.clip(t / 0.5, 0, 1) * np.clip((DUR - t) / 0.8, 0, 1)
out = np.tanh(out * 1.3)
out /= np.abs(out).max() / 0.9
pcm = (out * 32767).astype(np.int16)
stereo = np.stack([pcm, pcm], axis=1)
with wave.open(sys.argv[1] if len(sys.argv) > 1 else 'sound.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(stereo.tobytes())
print('chuffs:', k)
