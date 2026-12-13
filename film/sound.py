"""Assemble the voice at frame-locked scene offsets, add an original bell motif."""

import json
import os
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

os.chdir(Path(__file__).resolve().parent)
groups = json.load(open("timeline.json"))
times = json.load(open("times.json"))
SR = 24000
total = round(sum(k[0] for k in groups) * SR / 24)
samples = np.zeros(total, np.float32)
for i, row in enumerate(times):
    rate, y = wavfile.read(f"../voice/full/{i:03d}.wav")
    assert rate == SR
    start = round(row["start"] * SR)
    assert abs(start + len(y) - SR * row["end"]) < 1
    samples[start : start + len(y)] = y / 32768.0
samples = sosfilt(butter(2, 64, btype="highpass", fs=SR, output="sos"), samples).astype(
    np.float32
)
wavfile.write("voice.wav", SR, (np.clip(samples, -1, 1) * 32767).astype(np.int16))


def hit(pos, n, vol=0.024, rel=1):
    start = round(pos * SR)
    t = np.arange(min(SR * 5, total - start), dtype="float64") / SR
    if start < 0 or len(t) == 0:
        return
    p = 2 * np.pi * 440 * 2 ** ((n - 69) / 12) * t
    a = np.exp(-2.1 * t / rel) * (1 - np.exp(-55 * t)) * np.clip((t[-1] - t) * 2, 0, 1)
    sig = (
        0.83 * np.cos(p)
        + 0.22 * np.cos(p * 1.002)
        + 0.23 * np.sin(2.001 * p) * np.exp(-2 * t)
        + 0.13 * np.cos(p * 3.03) * np.exp(-4 * t)
    ) * a
    samples[start : start + len(t)] += vol * sig


def at(s, u):
    g = groups[s]
    return g[2] + np.interp(u, np.arange(len(g[1])), g[1])


for i, n in enumerate([50, 57, 64]):
    hit(0.07 + i * 0.13, n, 0.026, 1.45)
for s, ns in [
    (3, [38, 57, 64, 69, 73]),
    (4, [43, 59, 66]),
    (6, [45, 64, 69]),
    (11, [47, 62, 69]),
    (13, [38, 54, 64]),
    (18, [43, 57, 66]),
    (20, [45, 61, 64]),
    (21, [47, 62, 69]),
    (24, [38, 57, 66, 73]),
]:
    for j, n in enumerate(ns):
        hit(groups[s][2] - 0.09 + 0.14 * j, n, 0.026 if j else 0.038, 1.62)
for i, pos in enumerate([1.04, 1.33, 1.91]):
    hit(at(13, pos), [66, 69, 76][i], 0.013, 0.72)
for i in range(6):
    hit(at(16, 3.06 + i * 0.13), [57, 59, 62, 64, 66, 69][i], 0.012, 0.71)
for i, pos in enumerate([1.39, 1.61, 1.88]):
    hit(at(7, pos), [57, 62, 66][i], 0.013, 0.78)
hit(at(5, 2.26), 74, 0.016, 1.2)
hit(at(18, 4.36), 69, 0.022, 1.4)
for dt, n in [
    (-0.56, 38),
    (-0.31, 57),
    (-0.09, 62),
    (0.23, 66),
    (0.89, 69),
    (1.68, 76),
    (2.4, 73),
    (3, 69),
    (3.44, 57),
    (4.2, 43),
    (4.38, 62),
    (4.70, 66),
    (5.25, 69),
    (5.77, 38),
    (6.05, 57),
    (6.29, 64),
    (6.62, 74),
]:
    hit(groups[25][2] + dt, n, 0.05 if n < 60 else 0.032, 2.55)
print("Duration", total / SR, "peak", max(abs(samples)))
wavfile.write("score.wav", SR, (np.tanh(samples * 1.36) * 30000).astype(np.int16))
