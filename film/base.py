import functools
import hashlib
import json
import math
import os
import subprocess
import time
from math import atan2, cos, pi, sin
from pathlib import Path

import av
import cairocffi as c
import fitz
import numpy as np
from PIL import Image

os.chdir(Path(__file__).resolve().parent)
for d in ["test", "cache", "renders"]:
    Path(d).mkdir(exist_ok=True)
cache = functools.lru_cache
D = dict(np.load("data.npz"))
W, H, FPS = 1600, 900, 24
bg = "08121E"
fg = "F7F4E9"
aqua = "55E4CF"
blue = "6EBDFF"
gold = "FFD073"
coral = "FF8576"
iris = "BCABFF"
muted = "A8BACE"
gray = "73879D"
grid = "355168"
serif = "P052"
sans = "Open Sans"
mono = "DejaVu Sans Mono"


def clamp(x):
    return min(1, max(0, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def f(u, l=0, r=1):
    return ease((u - l) / (r - l))


def rise(u, l=0, r=0.17):
    return f(u, l, r)


def span(u, a, b, s=0.12):
    return f(u, a, a + s) * (1 - f(u, b - s, b))


def mix(a, b, k):
    return a + (b - a) * k


@cache(None)
def rgb(col):
    return tuple(int(col[i : i + 2], 16) / 255 for i in (0, 2, 4))


def tween(c1, c2, t):
    return "".join(f"{round(255 * mix(a, b, t)):02X}" for a, b in zip(rgb(c1), rgb(c2)))


def source(col, alpha=1):
    ctx.set_source_rgba(*rgb(col), clamp(alpha))


def rect(x, y, w, h, col=fg, a=1):
    if a < 0.001:
        return
    source(col, a)
    ctx.rectangle(x, y, w, h)
    ctx.fill()


def seg(x, y, xx, yy, col=fg, w=3, a=1, q=1, dash=()):
    if a < 0.001 or q <= 0:
        return
    source(col, a)
    ctx.set_line_width(w)
    ctx.move_to(x, y)
    ctx.line_to(mix(x, xx, q), mix(y, yy, q))
    if dash:
        ctx.set_dash(dash)
    ctx.stroke()
    if dash:
        ctx.set_dash([])


def arrow(x, y, X, Y, col=aqua, w=3, a=1, q=1, head=15):
    if a < 0.001 or q <= 0:
        return
    X = mix(x, X, q)
    Y = mix(y, Y, q)
    u = atan2(Y - y, X - x)
    seg(x, y, X, Y, col, w, a)
    for b in [u - 0.52, u + 0.52]:
        seg(X, Y, X - head * cos(b), Y - head * sin(b), col, w, a)


def disc(x, y, r, col=fg, a=1, w=0, start=0, end=2 * pi):
    if a <= 0.001 or r <= 0.001 or end <= start:
        return
    source(col, a)
    ctx.new_path()
    ctx.arc(x, y, r, start, end)
    if w:
        ctx.set_line_width(w)
        ctx.stroke()
    else:
        ctx.fill()


def point(x, y, r=7, col=gold, a=1):
    if a <= 0.001:
        return
    for sc, v in [(4, 0.04), (2.5, 0.1), (1.6, 0.17), (1, 1)]:
        disc(x, y, r * sc, col, a * v)


def path(points, col=fg, w=2, a=1, q=1, fill=False):
    if a <= 0.001 or q <= 0 or len(points) < 2:
        return
    n = int(q * (len(points) - 1)) + 1
    if n < 2:
        return
    source(col, a)
    ctx.set_line_width(w)
    it = iter(points[:n])
    ctx.move_to(*next(it))
    for x, y in it:
        ctx.line_to(x, y)
    if fill:
        ctx.close_path()
        ctx.fill()
    else:
        ctx.stroke()


def curve(x, y, col=fg, w=3, a=1, q=1, glow=False):
    if a <= 0.001:
        return
    pairs = list(zip(x.tolist(), y.tolist()))
    if glow:
        path(pairs, col, w * 3, a * 0.12, q)
    path(pairs, col, w, a, q)


def text(
    t,
    x,
    y,
    size=40,
    col=fg,
    a=1,
    font=sans,
    align="c",
    bold=False,
    italic=False,
    limit=1500,
):
    if a < 0.002 or size < 1 or not t:
        return
    t = str(t)
    ctx.select_font_face(font, 1 if italic else 0, 1 if bold else 0)
    ctx.set_font_size(size)
    l, b, w, h, aw, ah = ctx.text_extents(t)
    if w > limit:
        ctx.set_font_size(size * limit / w)
        l, b, w, h, aw, ah = ctx.text_extents(t)
    dx = {"c": w / 2, "l": 0, "r": w}[align]
    source(col, a)
    ctx.move_to(x - l - dx, y - b - h / 2)
    ctx.show_text(t)


def title(t, y=143, s=60, a=1, x=800, col=fg):
    text(t, x, y, s, col, a, serif)


def tag(t, x, y, col=muted, a=1, size=25, align="c"):
    text(t, x, y, size, col, a, sans, align, True)


def small(t, x, y, col=muted, a=1, s=29, align="c"):
    text(t, x, y, s, col, a, sans, align)


def num(t, x, y, col=fg, a=1, s=38):
    text(t, x, y, s, col, a, mono)


def chapter(t, col=aqua):
    seg(64, 57, 104, 57, col, 4)
    tag(t, 126, 57, col, 1, 22, "l")


def formula_file(t):
    return Path("cache") / (hashlib.sha256(t.encode()).hexdigest()[:22] + ".png")


def prep(t):
    p = formula_file(t)
    if p.exists():
        return
    tex = (
        r"""\documentclass[border=0.7pt]{standalone}
\usepackage{amsmath,amssymb,xcolor}
\newcommand\A[1]{\textcolor[HTML]{55E4CF}{#1}}
\newcommand\B[1]{\textcolor[HTML]{6EBDFF}{#1}}
\newcommand\Y[1]{\textcolor[HTML]{FFD073}{#1}}
\newcommand\R[1]{\textcolor[HTML]{FF8576}{#1}}
\newcommand\V[1]{\textcolor[HTML]{BCABFF}{#1}}
\newcommand\D[1]{\textcolor[HTML]{A8BACE}{#1}}
\begin{document}\color[HTML]{F7F4E9}$\displaystyle """
        + t
        + r"""$\end{document}"""
    )
    file = "temp" + str(os.getpid())
    Path("cache/" + file + ".tex").write_text(tex)
    cp = subprocess.run(
        ["pdflatex", "-halt-on-error", "-interaction=batchmode", file + ".tex"],
        cwd="cache",
        capture_output=True,
    )
    if cp.returncode:
        raise ValueError(t + " " + Path("cache/" + file + ".log").read_text()[-600:])
    with fitz.open("cache/" + file + ".pdf") as pdf:
        pix = pdf[0].get_pixmap(matrix=fitz.Matrix(11, 11), alpha=True)
        pix.save(str(p))


@cache(100)
def loadtex(t):
    prep(t)
    return c.ImageSurface.create_from_png(str(formula_file(t)))


def M(t, x, y, size=52, a=1, limit=1440):
    if a < 0.002:
        return
    img = loadtex(t)
    ww, hh = img.get_width(), img.get_height()
    sc = min(size / 109.6, limit / ww)
    ctx.save()
    ctx.translate(x - ww * sc / 2, y - hh * sc / 2)
    ctx.scale(sc, sc)
    ctx.set_source_surface(img)
    ctx.get_source().set_filter(c.FILTER_BILINEAR)
    ctx.paint_with_alpha(clamp(a))
    ctx.restore()


def gridbox(x, y, w, h, dx, dy, a=0.5):
    for u in np.arange(x, x + w + 1, dx):
        seg(u, y, u, y + h, grid, 1.25, a)
    for v in np.arange(y, y + h + 1, dy):
        seg(x, v, x + w, v, grid, 1.25, a)


def plane(x, y, scale, left, right, bottom, top, a=1):
    for i in range(left, right + 1):
        seg(
            x + i * scale,
            y - top * scale,
            x + i * scale,
            y - bottom * scale,
            muted if i == 0 else grid,
            2 if i == 0 else 1.25,
            a * (0.8 if i == 0 else 0.65),
        )
    for j in range(bottom, top + 1):
        seg(
            x + left * scale,
            y - j * scale,
            x + right * scale,
            y - j * scale,
            muted if j == 0 else grid,
            2 if j == 0 else 1.25,
            a * (0.8 if j == 0 else 0.65),
        )


def lat(x, y, s, n=3, dy=None, sk=0, col=muted, a=0.8, rr=4):
    dy = dy or s
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            disc(x + i * s + sk * j, y - j * dy, rr, col, a)


@cache(5)
def back(w):
    h = w * 9 // 16
    surf = c.ImageSurface(c.FORMAT_RGB24, w, h)
    b = c.Context(surf)
    b.scale(w / 1600, w / 1600)
    grad = c.RadialGradient(660, 440, 100, 740, 465, 1100)
    grad.add_color_stop_rgb(0, *rgb("0C1B2B"))
    grad.add_color_stop_rgb(1, *rgb("050C15"))
    b.set_source(grad)
    b.paint()
    rnd = np.random.default_rng(9)
    for x, y, r in rnd.uniform(0, 1, (175, 3)):
        b.arc(x * 1600, y * 900, 0.4 + r * 0.85, 0, 2 * pi)
        b.set_source_rgba(0.4, 0.6, 0.85, r * 0.14)
        b.fill()
    return surf


def schedule():
    paras = Path("script.txt").read_text().strip().split("\n\n")
    lines = json.load(open("../voice/full/manifest.json"))
    groups = []
    times = []
    idx = 0
    offset = 0
    for j, para in enumerate(paras):
        tt = 0.45 if j else 0.7
        starts = []
        for s in para.splitlines():
            starts.append(tt)
            d = lines[idx]["duration"] if idx < len(lines) else len(s.split()) / 2.7
            times.append(dict(start=offset + tt, end=offset + tt + d, text=s, scene=j))
            idx += 1
            tt += d + 0.42
        frames = math.ceil((tt + 0.55 + (j == 24) * 1.00) * FPS)
        groups.append((frames, starts + [frames / FPS], offset))
        offset += frames / FPS
    groups.append((FPS * 9, [0.3, 9], offset))
    return groups, times


def frame(scene, i, group, w):
    global ctx
    frames, starts, offset = group
    t = i / FPS
    u = np.interp(t, starts, range(len(starts)))
    h = w * 9 // 16
    buf = np.empty((h, w, 4), np.uint8)
    surf = c.ImageSurface.create_for_data(buf, c.FORMAT_RGB24, w, h)
    ctx = c.Context(surf)
    ctx.set_source_surface(back(w))
    ctx.paint()
    ctx.scale(w / 1600, w / 1600)
    ctx.set_line_cap(c.LINE_CAP_ROUND)
    ctx.set_line_join(c.LINE_JOIN_ROUND)
    fo = c.FontOptions()
    fo.set_hint_style(c.HINT_STYLE_NONE)
    fo.set_hint_metrics(c.HINT_METRICS_OFF)
    ctx.set_font_options(fo)
    scene(u, t)
    fade = 1 - f(t, 0, 0.38) * f((frames - i) / FPS, 0.02, 0.38)
    if fade > 0.001:
        ctx.identity_matrix()
        ctx.set_source_surface(back(w))
        ctx.paint_with_alpha(fade)
    surf.flush()
    return buf


def main(scenes):
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("ids", nargs="*", type=int)
    p.add_argument("--render", action="store_true")
    p.add_argument("--width", type=int, default=1920)
    p.add_argument("--at", type=float, nargs="+")
    p.add_argument("--short", action="store_true")
    args = p.parse_args()
    groups, times = schedule()
    if len(json.load(open("../voice/full/manifest.json"))) == len(times):
        Path("times.json").write_text(json.dumps(times, indent=1, ensure_ascii=False))
        Path("timeline.json").write_text(json.dumps(groups, indent=1))
    for j in args.ids or range(len(scenes)):
        scene = scenes[j]
        group = groups[j]
        total, ss, off = group
        if not args.render:
            for u in args.at or (
                np.arange(len(ss) - 1) + 0.75 if not args.short else [len(ss) - 1.35]
            ):
                i = round(FPS * np.interp(u, range(len(ss)), ss))
                z = frame(scene, i, group, 1280)
                Image.fromarray(z[:, :, 2::-1]).save(
                    f"test/{j:02d}-{u:.2f}.jpg", quality=93
                )
        else:
            w = args.width
            start = time.time()
            print(f"{j:02d} | {total / FPS:.1f}s | {total} frames", flush=True)
            with av.open(f"renders/{j:02d}.mp4", mode="w") as out:
                st = out.add_stream("libx264", rate=FPS)
                st.width = w
                st.height = w * 9 // 16
                st.pix_fmt = "yuv420p"
                st.codec_context.thread_count = 2
                st.options = {
                    "preset": "veryfast",
                    "crf": "16",
                    "tune": "animation",
                    "g": "72",
                    "bf": "2",
                }
                for i in range(total):
                    buf = frame(scene, i, group, w)
                    vf = av.VideoFrame.from_numpy_buffer(buf, format="bgra")
                    for pk in st.encode(vf):
                        out.mux(pk)
                for pk in st.encode():
                    out.mux(pk)
            print(f"encoded in {time.time() - start:.2f}s", flush=True)
