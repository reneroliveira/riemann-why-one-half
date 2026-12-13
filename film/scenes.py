import math
from math import cos, exp, log, pi, sin, sqrt

import numpy as np
from base import (
    D,
    M,
    aqua,
    arrow,
    blue,
    chapter,
    clamp,
    coral,
    curve,
    disc,
    f,
    fg,
    gold,
    gray,
    grid,
    gridbox,
    iris,
    lat,
    main,
    mix,
    muted,
    num,
    path,
    plane,
    point,
    rect,
    seg,
    serif,
    small,
    span,
    tag,
    text,
    title,
    tween,
)


def opening(u, t):
    title("Choose six out of twelve", 142, 66)
    for i in range(12):
        a = f(t, 0.16 + i * 0.06, 0.75 + i * 0.06)
        k = 1 if i in (1, 3, 4, 7, 9, 10) else 0
        d = k * f(u, 0.28 + i * 0.04, 0.44 + i * 0.04)
        x = 184 + 112 * i
        y = 320 - 35 * d + 20 * (1 - a)
        col = tween(gray, aqua, d)
        disc(x, y - 27, 17, col, a)
        disc(x, y + 24, 32, col, a, 0, pi, 2 * pi)
        if d:
            disc(x, y - 8, 55 + 6 * sin(t * 1.7 - i), col, 0.16 * d, 2)
    b = f(u, 0.76, 1.26)
    M(r"\binom{12}{6}", 800 - 155 * b, 510, 76)
    M(r"=\;\Y{924}", 909, 510, 89, f(u, 0.95, 1.29))
    q = f(u, 2.02, 2.32)
    for k, s in [(0, 7), (1, 11)]:
        a = f(u, 2.15 + k * 0.31, 2.4 + k * 0.31)
        xx = 680 + 240 * k
        seg(800, 604, xx, 678, gold, 2, 0.75 * a, a)
        disc(xx, 732, 54, gold, 0.95 * a, 2)
        num(str(s), xx, 732, gold, a, 50)


def factorial(u, t):
    chapter("01    COUNTING BY DIVISIBILITY")
    M(r"\binom{12}{6}=\frac{12!}{6!\,6!}", 800, 165, 56, f(t, 0, 0.95))
    k = f(u, 0.33, 0.86)
    for i in range(6):
        x = 432 + i * 147
        for j in [0, 1]:
            hi = (i == 0 or i == 4) and not j
            q = f(u, 0.24 + 0.06 * i, 0.48 + 0.06 * i)
            g = f(u, 1 + 0.07 * i, 1.25 + 0.07 * i) if hi else 0
            if g:
                disc(x, 329, 48, gold, 0.15 * g)
                disc(x, 329, 48, gold, 0.98 * g, 2.5)
            num(
                str(7 + i if not j else 1 + i),
                x,
                329 + 142 * j,
                tween(fg, gold, g),
                q,
                53,
            )
            if i < 5:
                disc(x + 74, 329 + 142 * j, 4, gray, q)
    seg(354, 400, 1246, 400, muted, 2, k, k)
    l = f(u, 2, 2.42)
    s = f(u, 3.05, 3.5)
    M(r"\Y{7\cdot11}\ \mid\ 924", 800, 611, 58, l * (1 - s))
    M(r"\Y{7\cdot11}\ \leq\ \binom{12}{6}\ <\ \A{2^{12}}", 800, 611, 57, s)
    small("All subsets of twelve people", 800, 748, aqua, f(u, 3.46, 3.82))


def bound(u, t):
    chapter("01    COUNTING BY DIVISIBILITY")
    title("A product of primes", 145)
    h = f(u, 0.17, 0.55)
    for i in range(1, 25):
        y = 322
        xx = 104 + (i - 1) * 60
        q = (
            f(u, 0.33 + 0.022 * (i - 12), 0.55 + 0.022 * (i - 12))
            if i in (13, 17, 19, 23)
            else 0
        )
        if i > 12:
            rect(xx - 28, y - 61, 56, 124, blue, h * 0.085)
        num(str(i), xx, y, tween(muted, gold, q), f(t, 0.03 * i, 0.03 * i + 0.4), 32)
        if q:
            disc(xx, y + 46, 6, gold, q)
    seg(70, 251, 781, 251, gray, 2, h)
    seg(795, 251, 1518, 251, aqua, 2, h)
    small("1 through n", 430, 215, muted, h, 25)
    small("n + 1 through 2n", 1155, 215, aqua, h, 25)
    M(
        r"\prod_{n<p\le 2n}\Y{p}\quad\leq\quad\binom{2n}{n}\quad\leq\quad\A{4^n}",
        800,
        496,
        59,
        f(u, 0.69, 1.26),
    )
    arrow(800, 595, 800, 643, muted, 3, f(u, 2, 2.18), f(u, 2, 2.16))
    M(r"\sum_{n<p\le 2n}\Y{\log p}\ \leq\ \A{n\log4}", 800, 736, 54, f(u, 2.08, 2.38))


def rosette(x, y, r, t, a=1):
    z = D["z"]
    z = z[::3]
    for j in range(13):
        ang = t * 0.042 + 0.037 * j
        p = (z - 0.48) * np.exp(1j * ang) * (r * (1 - 0.046 * j) / 2.42)
        curve(
            x + p.real,
            y - p.imag,
            tween(blue, aqua, j / 12),
            2.3,
            a * (0.54 - j * 0.029),
            0.99,
        )
    p = (z - 0.48) * np.exp(1j * t * 0.042) * (r / 2.42)
    curve(x + p.real, y - p.imag, gold, 3, a, ((t * 0.07) % 1))
    i = int(len(z) * ((t * 0.07) % 1))
    point(x + p.real[i], y - p.imag[i], 7, gold, a)


def intro(u, t):
    rosette(1165, 454, 431, t, 0.83)
    tag("THE RIEMANN HYPOTHESIS", 95, 207, gold, 1, 26, "l")
    text("Why one half?", 89, 331, 107, fg, 1, serif, "l")
    seg(94, 426, 763, 426, grid, 2, 1, f(t, 0.5, 3))
    text("Levent Alpöge & Claude", 95, 509, 50, aqua, f(u, 0.24, 0.63), serif, "l")
    small(
        "Formal proof in Lean  ·  November 2026", 95, 590, muted, f(u, 1, 1.4), 31, "l"
    )
    small("Following Michael Rubinstein’s guide", 95, 713, fg, f(u, 2, 2.4), 29, "l")


def euler(u, t):
    chapter("02    THE ZETA FUNCTION")
    M(r"\B{\zeta(s)}=\sum_{n=1}^{\infty}\frac{1}{n^s}", 519, 196, 66, f(t, 0.1, 1))
    M(r"=\prod_{p\ {\rm prime}}\frac{1}{1-p^{-s}}", 1086, 196, 61, f(u, 0.93, 1.46))
    M(r"\D{\operatorname{Re}(s)>1}", 800, 347, 38, f(u, 0.88, 1.24))
    for j, (col, p) in enumerate([(blue, 2), (gold, 3)]):
        y = 463 + 112 * j
        d = f(u, 1.26 + 0.19 * j, 1.55 + 0.19 * j)
        small(f"p = {p}", 290, y, col, d, 33)
        for i in range(4):
            x = 496 + i * 217
            sel = f(u, 2.26, 2.58) if (j, i) in [(0, 2), (1, 1)] else 0
            if sel:
                disc(x, y, 52, col, 0.15 * sel)
                disc(x, y, 52, col, sel, 2)
                seg(
                    x, y + 53, 800 + (1 - j * 2) * 65, 706, col, 2.5, sel * 0.8, sel
                ) if j else seg(
                    x + 41, y + 34, x + 113, y + 93, col, 2.5, sel * 0.8, sel
                )
                if j == 0:
                    seg(x + 113, y + 93, 865, 706, col, 2.5, sel * 0.8, sel)
            M("1" if not i else str(p**i) + r"^{-s}", x, y, 42, d)
            if i < 3:
                small("+", x + 113, y, muted, d, 36)
        small("+   · · ·", 1323, y, muted, d, 38)
    M(r"\B{4^{-s}}\cdot\Y{3^{-s}}=\A{12^{-s}}", 800, 766, 54, f(u, 2.46, 2.86))


def zeta(u, t):
    chapter("02    THE ZETA FUNCTION")
    M(r"s=\B{\tfrac12}+\Y{it}", 392, 139, 51)
    M(r"\A{\zeta(s)}", 1122, 139, 56)
    plane(1111, 465, 117, -2, 3, -2, 2, 0.92)
    seg(214, 216, 214, 697, muted, 2)
    seg(570, 216, 570, 697, muted, 2)
    rect(214, 216, 356, 481, blue, 0.075 * f(u, 0, 0.7))
    seg(145, 697, 633, 697, muted, 2)
    seg(392, 697, 392, 216, blue, 3, 1, f(u, 0.2, 0.8))
    for n in range(0, 35, 5):
        y = 697 - n * 14
        seg(214, y, 570, y, grid, 1.5, 0.69)
        if n:
            small(str(n) + "i", 188, y, muted, 1, 22, "r")
    for x, lab in [(214, "0"), (392, "½"), (570, "1")]:
        num(lab, x, 736, blue if x == 392 else muted, 1, 32)
    arrow(681, 465, 794, 465, muted, 3, 0.8)
    roots = D["zeros"][:5]
    h = roots[0] * f(u, 0.94, 2.26) + (34 - roots[0]) * f(u, 2.72, 3.87)
    idx = np.searchsorted(D["t"], h, side="right")
    z = D["z"][:idx]
    last = np.interp(h, D["t"], D["z"])
    curve(1111 + 117 * z.real, 465 - 117 * z.imag, aqua, 3.2, 0.98, 1, True)
    for j, r in enumerate(roots):
        if h >= r - 0.001:
            point(392, 697 - r * 14, 7, aqua)
            disc(
                1111, 465, 11 + 35 * min(1, abs(r - h)), gold, max(0, 1 - abs(r - h)), 2
            )
    point(392, 697 - h * 14, 8, gold)
    point(1111 + 117 * last.real, 465 - 117 * last.imag, 8, gold)
    small("0", 1087, 494, fg, 1, 24)
    for j in (-1, 1, 2, 3):
        small(str(j), 1111 + j * 117, 493, muted, 1, 20)
    num(f"t = {h:7.4f}", 1111, 760, gold, 1 - f(u, 2.96, 3.15), 32)
    M(
        r"\A{\zeta(\rho)=0}\quad\Longrightarrow\quad\B{\operatorname{Re}(\rho)=\tfrac12}",
        1111,
        767,
        42,
        f(u, 3.1, 3.45),
        775,
    )


scenes = [opening, factorial, bound, intro, euler, zeta]
weights = {2: 2, 3: 3, 4: 2, 5: 5, 7: 7, 8: 2, 9: 3, 11: 11, 13: 13, 16: 2}


def spectrum(u, t):
    chapter("03    WHAT THE PRIMES COUNT")
    title("Which integers get a vote?", 147)
    for n in range(2, 17):
        x = 109 + (n - 2) * 99
        p = weights.get(n, 0)
        q = f(u, 0.90 + 0.032 * n, 1.25 + 0.032 * n)
        if p and p != n:
            q = f(u, 1.52 + 0.013 * n, 1.74 + 0.013 * n)
        co = {2: blue, 3: gold}.get(p, aqua)
        h = 77 * log(p) * q if p else 0
        if h > 1:
            rect(x - 16, 477 - h, 32, h, co, 0.35)
            seg(x, 477, x, 477 - h, co, 3, 0.85)
            point(x, 477 - h, 6, co)
        num(str(n), x, 523, tween(fg, co if p else gray, q), 1, 36)
        if p and q > 0.95:
            small("log " + str(p), x, 449 - h, co, f(q, 0.95, 1), 24)
        elif not p:
            small("0", x, 449, gray, f(u, 2.42, 2.8), 26)
    seg(62, 477, 1541, 477, muted, 2)
    d = f(u, 3.04, 3.33)
    M(
        r"\Lambda(p^h)=\Y{\log p}\qquad\D{(h=1,2,3,\ldots)}",
        800,
        689,
        51,
        f(u, 1.46, 1.84) * (1 - f(d, 0, 0.49)),
    )
    M(
        r"-\frac{\zeta^\prime(s)}{\zeta(s)}=\sum_{n=1}^\infty\frac{\A{\Lambda(n)}}{n^s}\qquad\D{\operatorname{Re}(s)>1}",
        800,
        691,
        51,
        f(d, 0.5, 1),
    )


def ramp(u, t):
    chapter("03    WHAT THE PRIMES COUNT")
    single = 1 - f(u, 2.07, 2.48)
    M(r"\Y{\log 5}\left(\frac{x}{5}-1\right)_{\!+}", 800, 151, 54, f(single, 0.5, 1))
    M(
        r"\B{S(x)}=\sum_{n\le x}\Lambda(n)\left(\frac{x}{n}-1\right)",
        800,
        149,
        49,
        1 - f(single, 0, 0.5),
    )
    x0 = 152
    dx = 78
    y0 = 684
    Y = lambda i: y0 - i * 107
    for n in range(1, 18):
        x = x0 + dx * n
        seg(x, 277, x, y0, grid, 1, 0.6)
        small(str(n), x, y0 + 39, gold if n % 5 == 0 else muted, 1, 25)
    seg(x0, y0, 1510, y0, muted, 2)
    arrow(x0, y0, x0, 244, muted, 2)
    xx = np.interp(
        u,
        [0, 0.82, 1.01, 1.31, 1.4, 1.61, 1.67, 1.92, 2.11, 2.84],
        [0.5, 4.8, 5, 5, 5, 10, 10, 15, 15, 17],
    )
    scale = mix(107, 17, f(u, 2.02, 2.36))
    for n, p in weights.items():
        if n == 5 or n > xx:
            continue
        h = scale * math.log(p) * (xx / n - 1)
        k = single * 0.4 + (1 - single) * 0.85
        seg(
            x0 + n * dx, y0, x0 + dx * xx, y0 - min(h, 420), aqua, 2, k
        ) if h <= 420 else seg(
            x0 + n * dx,
            y0,
            x0 + dx * n * (1 + 420 / (scale * math.log(p))),
            y0 - 420,
            aqua,
            2,
            k,
        )
    for i, st in [(1, "log 5"), (2, "2 log 5")]:
        y = y0 - i * scale * math.log(5)
        small(st, x0 - 26, y, gold, single, 23, "r")
        seg(x0, y, x0 + dx * 5 * (i + 1), y, gold, 1.5, 0.47 * single, 1, (6, 7))
    x = x0 + dx * xx
    seg(x, y0, x, 247, fg, 2, 0.56, 1, (6, 9))
    h = scale * log(5) * max(0, xx / 5 - 1)
    if xx >= 5:
        seg(x0 + dx * 5, y0, x, y0 - h, gold, 5)
        point(x, y0 - h, 8, gold)
    small("x", x, 235, gold, 1, 31)
    zz = np.linspace(1, xx, 140)
    yy = sum(log(p) * np.maximum(zz / n - 1, 0) for n, p in weights.items())
    b = f(u, 2.39, 2.88)
    curve(x0 + dx * zz, y0 - yy * scale, blue, 5, b, b, True)
    small("The positive part is zero until x reaches 5.", 800, 796, muted, single, 26)


def waves(u, t):
    chapter("03    WHAT THE PRIMES COUNT")
    x, G, S = D["x"], D["G"], D["S"]
    zoom = f(u, 0.97, 1.92)
    q = f(u, 1.91, 2.14)
    M(
        r"\B{G(x)}= S(x)-\left[x\log x-(1+\gamma)x\right]",
        800,
        160,
        52,
        1 - f(q, 0, 0.5),
    )
    M(
        r"\B{G(x)}\ \approx\ \Y{\log(2\pi)+2\operatorname{Re}\!\sum_{\operatorname{Im}\rho>0}\frac{x^\rho}{\rho(1-\rho)}}",
        800,
        156,
        46,
        f(q, 0.5, 1),
    )
    XX = 153 + 1306 * np.log(x / 12) / log(320 / 12)

    def Y(g):
        return mix(698 - S * 0.296, 697 - (g - 1.56) * 673, zoom)

    for val in [12, 20, 40, 80, 160, 320]:
        xx = 153 + 1306 * log(val / 12) / log(320 / 12)
        seg(xx, 253, xx, 697, grid, 1.2, 0.82)
        num(str(val), xx, 733, muted, 1, 24)
    for val in [1.6, 1.7, 1.8, 1.9, 2.0, 2.1]:
        y = 697 - (val - 1.56) * 673
        seg(153, y, 1459, y, grid, 1, 0.65 * zoom)
        num(f"{val:.1f}", 99, y, muted, zoom, 24)
    seg(153, 697, 1459, 697, muted, 1.5, 0.8)
    seg(153, 697, 153, 252, muted, 1.5, 0.8)
    if zoom < 1:
        curve(
            XX,
            698 - (S - G) * 0.296,
            coral,
            8,
            f(u, 0.23, 0.73) * (1 - zoom),
            f(u, 0.23, 0.75),
        )
    curve(XX, Y(G), blue, 5, 1, f(t, 0, 2), True)
    N = 1 + 79 * f(u, 2.39, 3.95) ** 3
    if q:
        k = int(N)
        g = D["waves"][k]
        g = mix(g, D["waves"][min(k + 1, 80)], N - k)
        curve(XX, Y(g), gold, 3.1, q, f(u, 2.01, 2.42))
        num(f"{k:2d} zero pair" + ("s" if k > 1 else " "), 1209, 800, gold, q, 29)
    small("Prime powers", 293, 800, blue, 1, 29)
    small("Smooth trend", 1211, 800, coral, f(u, 0.2, 0.5) * (1 - zoom), 29)
    small("x   ·   logarithmic scale", 778, 800, muted, 1, 25)


def exponent(u, t):
    chapter("03    WHAT THE PRIMES COUNT")
    M(r"\rho=\B{\beta}+\Y{it}\qquad x^\rho=\B{x^\beta}\,\Y{e^{it\log x}}", 800, 147, 60)
    q = f(u, 2.19, 2.83)
    beta = 0.5 + 0.25 * q
    freq = 6 + 3 * f(u, 1.22, 1.97)
    xx = np.linspace(0, 4, 721)
    X = 136 + 332 * xx
    amp = 219 * np.exp(beta * xx - 3)
    yy = amp * np.cos(freq * xx)
    z = 1 - f(u, 3.02, 3.44)
    seg(136, 477, 1480, 477, gray, 2)
    for k in range(5):
        seg(136 + k * 332, 260, 136 + k * 332, 700, grid, 1, 0.72)
        num(str(k), 136 + k * 332, 735, muted, 1, 24)
    small("log x", 1479, 734, muted, 1, 25)
    for s in [-1, 1]:
        curve(X, 477 + s * amp, blue, 2.3, z * 0.83, f(u, 0.3, 1.05))
    if z < 1:
        yy2 = amp * 0.87 * np.cos((freq + 0.72) * xx + 0.31)
        curve(X, 477 - yy2, iris, 2, 1 - z)
        curve(X, 477 - (yy + yy2), fg, 4, 1 - z)
    curve(X, 477 - yy, gold, 3, 0.6 + 0.4 * z, f(u, 0, 0.85), True)
    if z:
        num(f"β = {beta:0.2f}", 371, 290, blue, z, 32)
        num(f"t = {freq:0.1f}", 371, 663, gold, z, 31)
    small(
        "Illustration     •     Real part of a single term",
        800,
        793,
        muted,
        (1 - f(q, 0, 0.44)),
        28,
    )
    small(
        "Hypothetical zero off the line",
        800,
        793,
        coral,
        f(q, 0.48, 1) * (1 - f(u, 3, 3.18)),
        29,
    )
    small("Two waves can partly cancel.", 800, 793, fg, f(u, 3.20, 3.47), 29)


def target(u, t):
    chapter("03    WHAT THE PRIMES COUNT")
    title("An upper bound is enough", 142)
    M(
        r"\B{G(x)}\ \leq\ \Y{x^{1/2+\varepsilon}}\qquad\D{(\varepsilon>0)}",
        800,
        283,
        64,
        f(u, 0.06, 0.43),
    )
    a = f(u, 0.94, 1.48)
    xs = np.linspace(0, 1, 561)
    xx = 118 + 1354 * xs
    yy = 584 - 148 * xs**1.6
    # A schematic one-sided estimate, on the log scale.
    for i, (start, end) in enumerate([(0.16, 0.24), (0.33, 0.495), (0.62, 0.93)]):
        x1 = 118 + 1354 * start
        x2 = 118 + 1354 * end
        v = f(u, 1 + i * 0.12, 1.18 + i * 0.12)
        rect(x1, 403, (x2 - x1) * v, 304, aqua, 0.09 * v)
        seg(x1, 403, x1, 707, aqua, 2, v * 0.7)
        seg(x2, 403, x2, 707, aqua, 2, v * 0.7)
        if i == 2:
            M(r"\A{Y}", x1, 750, 38, v)
            M(r"\A{Y^{3/2}}", x2, 750, 38, v)
    seg(118, 707, 1472, 707, muted, 2)
    curve(xx, yy, gold, 3.5, 1, f(u, 0.24, 0.93))
    trace = yy + 51 + 28 * np.sin(xs * 58) * np.cos(7 * xs) + 14 * np.sin(114 * xs)
    curve(xx, trace, blue, 3.3, 1, f(u, 0.41, 1.66))
    small("Illustration  ·  intervals arbitrarily far out", 476, 758, muted, a, 26)
    i = int(560 * (0.62 + 0.31 * f(u, 1.66, 2.92)))
    arrow(xx[i], trace[i] - 2, xx[i], yy[i] + 2, fg, 2.8, f(u, 1.6, 1.84), 1, 10)
    point(xx[i], trace[i], 6, blue, f(u, 1.6, 1.84))


scenes += [spectrum, ramp, waves, exponent, target]


def polynomial(u, t):
    chapter("04    MULTIPLICITY")
    title("How many distinct roots?", 139)
    q = f(u, 1.04, 1.69)
    X = np.linspace(-1.19, 1.19, 530)
    poly = X * (X - 1) * (X + 1)
    Y = 416 - 305 * ((1 - q) * poly + q * poly**3 * 5.3)
    seg(140, 416, 1460, 416, muted, 2)
    curve(800 + 541 * X, Y, blue, 4, 1, f(u, 0, 0.84), True)
    for i, (x, name) in enumerate(zip([259, 800, 1341], ["−1", "0", "1"])):
        d = f(u, 0.1 + i * 0.27, 0.28 + i * 0.26)
        point(x, 416, 7, gold, d)
        num(name, x, 473, gold, d, 33)
        for j in range(3):
            a = f(u, 1 + 0.07 * i + 0.11 * j, 1.2 + 0.07 * i + 0.11 * j)
            if a:
                disc(x + 34 * (j - 1), 268 - 22 * (1 - a), 11, gold, a)
    a = f(u, 2.03, 2.41)
    M(r"P(z)=z(z-1)(z+1)", 800, 671, 51, (1 - f(q, 0, 0.49)) * f(u, 0.12, 0.41))
    M(
        r"P(z)=z^{\Y3}(z-1)^{\Y3}(z+1)^{\Y3}",
        800,
        671,
        55,
        f(q, 0.5, 1) * (1 - f(a, 0, 0.49)),
    )
    M(
        r"\#\,\text{distinct roots}\ \leq\ \frac{\B{\text{degree}}}{\Y{\text{minimum multiplicity}}}",
        800,
        664,
        47,
        f(a, 0.5, 1),
    )
    small(
        "Stepanov’s method   ·   counting points on curves",
        800,
        795,
        aqua,
        f(u, 3.04, 3.32),
        27,
    )


def brackets(x, y, w, h, a=1, col=muted):
    for d in [-1, 1]:
        X = x + d * w / 2
        path(
            [
                (X - d * 16, y - h / 2),
                (X, y - h / 2),
                (X, y + h / 2),
                (X - d * 16, y + h / 2),
            ],
            col,
            3,
            a,
        )


def matrix(x, y, L, col, a=1):
    brackets(x, y, 207, 193, a)
    for j, n in enumerate(L):
        num(str(n), x + (j % 2 - 0.5) * 94, y + (j // 2 - 0.5) * 89, col, a, 46)


def matrices(u, t):
    chapter("04    MULTIPLICITY")
    title("Repeated factors survive multiplication", 145, 56)
    k = f(u, 1.95, 2.31)
    x = 413 - 130 * k
    matrix(x, 360, [3, 6, 0, 3], blue, f(u, 0, 0.2))
    matrix(x + 257, 360, [3, 0, 3, 3], blue, f(u, 0.29, 0.55))
    matrix(797, 360, [3, 0, 0, 3], blue, f(k, 0.62, 1))
    num("=", x + 489 + 253 * k, 360, muted, f(u, 0.7, 0.93), 49)
    matrix(
        x + 723 + 253 * k,
        360,
        [27, 18, 9, 9] if k < 0.5 else [81, 54, 27, 27],
        gold,
        f(u, 0.82, 1.17) * abs(2 * k - 1),
    )
    d = f(u, 2.36, 2.74)
    M(
        r"\B{3}\times\B{3}+\B{6}\times\B{3}=\Y{27}=9\times 3",
        800,
        591,
        52,
        f(u, 1, 1.3) * (1 - f(k, 0, 0.49)),
    )
    M(
        r"\B{3}\cdot\B{3}\cdot\B{3}=\Y{27}",
        800,
        591,
        56,
        f(k, 0.5, 1) * (1 - f(d, 0, 0.49)),
    )
    M(
        r"\big(p^{e_1}A\big)\big(p^{e_2}B\big)=\Y{p^{e_1+e_2}}AB",
        800,
        584,
        58,
        f(d, 0.5, 1),
    )
    small("How can a matrix detect primes?", 800, 740, aqua, f(u, 3, 3.45), 37)


def theta(u, t):
    chapter("05    THETA LIFTS")
    title("Counting lattice points", 137)
    x, y, s = 404, 478, 83
    gridbox(x - 3 * s, y - 3 * s, s * 6, s * 6, s, s, 0.45)
    k = np.interp(
        u,
        [0, 0.6, 1, 1.1, 1.28, 1.41, 1.52, 1.66, 1.8, 1.91, 3.0, 3.99],
        [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 5, 5],
    )
    idx = round(k)
    r = s * sqrt(k)
    alpha = f(u, 0.51, 0.99)
    d = f(u, 3.15, 3.63)
    disc(x, y, r, gold, alpha * (1 - d), 3)
    n = sum(i * i + j * j == idx for i in range(-3, 4) for j in range(-3, 4))
    for i in range(-3, 4):
        for j in range(-3, 4):
            X = x + s * i
            Y = y + s * j
            p = i * i + j * j
            b = f(t, 0.10 * sqrt(p), 0.10 * sqrt(p) + 0.68)
            if abs(p - k) < 0.09 and d < 1:
                point(X, Y, 11, gold, b * (1 - d))
            disc(
                X,
                Y,
                mix(5, 3 + 15 * exp(-0.27 * p), d),
                tween(muted, aqua, d),
                b * (0.8 - 0.55 * (p == idx) * (1 - d)),
            )
    M(
        r"\Theta(q)=\sum_{a,b\in\mathbb Z}q^{a^2+b^2}",
        1105,
        302,
        54,
        f(u, 0.08, 0.65),
        730,
    )
    small("Squared radius", 945, 447, muted, 1 - f(d, 0, 0.49), 27)
    small("Points", 1261, 447, muted, 1 - f(d, 0, 0.49), 27)
    num(
        str(idx),
        945,
        529,
        gold,
        (1 - f(d, 0, 0.49)) * (1 - f(abs(k - idx), 0.08, 0.23)),
        66,
    )
    num(
        str(n),
        1261,
        529,
        aqua,
        (1 - f(d, 0, 0.49)) * (1 - f(abs(k - idx), 0.08, 0.23)),
        66,
    )
    M(r"1+\A4q+\A4q^2+\A4q^4+\A8q^5+\cdots", 1107, 681, 49, f(u, 2, 2.4), 786)
    M(r"q^{a^2+b^2}=\Y{e^{-c(a^2+b^2)}}", 1101, 472, 51, f(d, 0.5, 1), 705)
    small("c = −log q > 0", 1107, 563, muted, f(d, 0.5, 1), 27)


def lift(u, t):
    chapter("05    THETA LIFTS")
    title("A theta lift", 140)
    M(r"\B{f}\quad\longmapsto\quad\A{Tf}", 800, 249, 61, f(t, 0, 0.93))
    a = f(u, 0.31, 1.02)
    for x, col, label in [
        (269, blue, "Input lattices"),
        (1331, aqua, "Output lattices"),
    ]:
        for i in range(3):
            pos = 374 + 122 * i
            lat(
                x,
                pos,
                24,
                2,
                19,
                6 * (i - 1) * (1 if x < 800 else -1),
                col,
                0.9 * a,
                3.8,
            )
        small(label, x, 717, col, a, 31)
    p = f(u, 0.90, 1.3)
    brackets(800, 498, 381, 352, p)
    y0 = 386
    for i in range(3):
        for j in range(3):
            X = 675 + 125 * j
            Y = y0 + 112 * i
            val = clamp((u - 1.32) * 5.5)
            index = min(5, int((t * 0.6) % 6))
            sel = [(0, 0), (1, 2), (2, 1), (1, 0), (0, 2), (2, 2)][index]
            active = val * (sel == (i, j))
            if active:
                seg(334, 374 + 122 * j, X - 45, Y, blue, 2, active * 0.55)
                seg(X + 45, Y, 1267, 374 + 122 * i, aqua, 2, active * 0.55)
                disc(X, Y, 45, gold, active * 0.14)
            M(r"\Y{\theta^{(a)}}" if active else r"\D{\theta^{(a)}}", X, Y, 36, p)
    M(r"T_{ij}\ \propto\ \Y{\Theta_{ij}^{(a)}(0)}", 800, 766, 47, f(u, 1.6, 2.07))
    small("Finite model", 800, 304, muted, p, 22)


def lemniscate(u, t):
    chapter("05    THETA LIFTS")
    title("A model for divisibility", 140)
    a = f(u, 0.88, 1.28)
    # Bernoulli lemniscate and differential equation for sl
    th = np.linspace(0, 2 * pi, 501)
    x = 800 + 245 * np.cos(th) / (1 + np.sin(th) ** 2)
    y = 369 - 245 * (np.cos(th) * np.sin(th)) / (1 + np.sin(th) ** 2)
    curve(x, y, aqua, 4.2, 1 - a, f(u, 0, 0.87), True)
    M(
        r"\operatorname{sl}^{\prime\prime}=-2\operatorname{sl}^3,\quad \operatorname{sl}(0)=0,\quad \operatorname{sl}^\prime(0)=1",
        800,
        598,
        48,
        1 - a,
    )
    small("The lemniscate sine", 800, 728, muted, 1 - a, 30)
    M(r"\operatorname{sl}^{(17)}(0)=21\,224\,560\,896", 800, 267, 59, a)
    M(r"= 2^8\cdot\Y{3^6}\cdot7^2\cdot11\cdot211", 800, 399, 61, f(u, 1.18, 1.54))
    for j in range(6):
        q = f(u, 1.39 + 0.062 * j, 1.53 + 0.062 * j)
        disc(562 + 95 * j, 526, 32, gold, 0.10 * q)
        num("3", 562 + 95 * j, 526, gold, q, 39)
    d = f(u, 2.92, 3.25)
    M(
        r"\mathbb Z[i]\colon\quad 5=(2+i)(2-i)\qquad\Y{3}\ \text{is inert}",
        800,
        685,
        46,
        f(u, 2.03, 2.48) * (1 - f(d, 0, 0.49)),
    )
    M(
        r"v_p\!\left(\operatorname{sl}^{(a)}(0)\right)\geq\left\lfloor\frac{ap}{p^2-1}\right\rfloor\qquad\left\lfloor\frac{17\cdot\Y3}{\Y3^2-1}\right\rfloor=\Y6",
        800,
        687,
        47,
        f(d, 0.50, 1),
    )
    M(r"\D{p\equiv3\pmod{4}}", 800, 801, 32, d)


def chain(x, y, n, dx, a, k):
    for j in range(n):
        X = x + j * dx
        if j < n - 1:
            b = clamp(k - j)
            arrow(X + 57, y, X + dx - 57, y, gray, 2, a)
            arrow(X + 57, y, X + dx - 57, y, gold, 3, a, b)
            if b > 0 and b < 1:
                point(X + 57 + (dx - 114) * b, y, 7, gold, a)
        lat(
            X,
            y,
            19,
            2,
            19,
            4 * sin(j * 2.6),
            tween(gray, aqua, clamp(k - j + 1)),
            a,
            3.6,
        )


def ramps2(u, t):
    chapter("05    THETA LIFTS")
    title("Where the ramp comes from", 149)
    small(
        "Inert prime p    ·    odd exponent h    ·    weight w > 0",
        800,
        244,
        muted,
        f(u, 0.07, 0.55),
        30,
    )
    a = f(u, 2.02, 2.48)
    M(
        r"\left(\frac{\B{a}}{p^h}-\Y{w}\right)_{\!+}",
        800 - 267 * a,
        389,
        65,
        f(u, 0.77, 1.25),
    )
    M(r"=\Y{w}\left(\frac{\A{x}}{p^h}-1\right)_{\!+}", 989, 389, 65, f(a, 0.58, 1))
    b = f(u, 2.86, 3.24)
    M(r"\A{x}=\frac{\B{a}}{\Y{w}}", 800, 600, 58, a * (1 - b))
    small("Derivative order", 565, 596, blue, span(u, 1.07, 2.03), 32)
    small("Weight to subtract", 1029, 596, gold, span(u, 1.46, 2.03), 32)
    chain(247, 630, 7, 184, b, 6 * f(u, 2.98, 3.87))
    small("One more lift, one more contribution to divisibility", 800, 760, aqua, b, 28)


def volume(u, t):
    chapter("05    THETA LIFTS")
    title("How large is the map?", 142)
    a = f(u, 0.77, 1.65)
    for j, x in enumerate([394, 1206]):
        m = a * j
        dx = 53 + 44 * m
        h = 54 + 14 * m
        sk = 27 * m
        col = [blue, aqua][j]
        lat(x, 406, dx, 3, h, sk, col, 0.78, 4)
        corners = [
            (x, 406),
            (x + dx, 406),
            (x + dx + sk, 406 - h),
            (x + sk, 406 - h),
            (x, 406),
        ]
        path(corners, col, 1, 0.29, 1, True)
        path(corners, col, 2.6, 0.9)
        arrow(x, 406, x + dx + 2 * sk, 406 - h * 2, gold, 4, 1, f(u, 0.88, 1.3))
        point(x, 406, 6, gold)
    arrow(644, 406, 895, 406, muted, 3, 1, f(u, 0.08, 0.67))
    M(r"T", 782, 350, 45)
    d = f(u, 2.01, 2.37)
    b = f(u, 2.91, 3.19)
    small("Source lattice", 394, 665, blue, 1 - d, 31)
    small("Target lattice", 1206, 665, aqua, 1 - d, 31)
    M(
        r"\Y{\text{divisibility}}\ \leq\ \B{\text{log norm}}+\A{\text{lattice corrections}}",
        800,
        693,
        46,
        d * (1 - b),
    )
    small("Schematic form of the slope inequality", 800, 777, muted, d * (1 - b), 26)
    for i in range(9):
        theta = -pi / 2 + pi * i / 9 + 0.2
        arrow(
            1206,
            406,
            1206 + 212 * cos(theta),
            406 - 212 * sin(theta),
            iris,
            3,
            b,
            f(u, 3.04 + 0.045 * i, 3.34 + 0.05 * i),
            12,
        )
    small("Two further estimates from the formal proof", 800, 678, muted, b, 27)
    small("Control denominators", 443, 757, gold, b, 33)
    small("Span almost all of the target", 1116, 757, iris, f(u, 3.22, 3.55), 33)


scenes += [polynomial, matrices, theta, lift, lemniscate, ramps2, volume]


def balance(u, t):
    chapter("06    WHY ONE HALF?")
    title("How long should the chain be?", 131, 58)
    M(r"x=10\,000", 800, 227, 44, 1 - f(u, 4.33, 4.49))
    M(r"\Y{m=\sqrt{x}}", 800, 227, 50, f(u, 4.49, 4.68))
    # fixed logarithmic scales, one shared vertical coordinate for both costs
    x0, X = 184, 1121
    y0, Y = 698, 302

    def xval(v):
        return x0 + (X - x0) * (v - 0.7) / 2.6

    def yval(v):
        return y0 + (Y - y0) * (v - 0.7) / 2.6

    for i in range(1, 4):
        x = xval(i)
        y = yval(i)
        seg(x, Y, x, y0, grid, 1.5, 0.8)
        seg(x0, y, X, y, grid, 1.5, 0.8)
        num(str(10**i), x, y0 + 39, muted, 1, 28)
        num(str(10**i), x0 - 61, y, muted, 1, 27)
    seg(x0, Y, x0, y0, muted, 2)
    seg(x0, y0, X, y0, muted, 2)
    small("Number of lifts  m", 652, 803, muted, 1, 26)
    small("Cost", 121, 266, muted, 1, 25)
    v = 1.41 - 0.41 * f(u, 2.85, 3.21) + 2 * f(u, 3.26, 3.55) - f(u, 3.87, 4.31)
    m = round(10**v)
    v = math.log10(m)
    x = xval(v)
    a = f(u, 0.96, 1.75)
    b = f(u, 1.95, 2.53)
    seg(x0, Y, X, y0, blue, 5, a, a)
    seg(x0, y0, X, Y, aqua, 5, b, b)
    sel = f(u, 2.63, 2.97)
    seg(x, Y, x, y0, gold, 2, sel, 1, (5, 6))
    point(x, yval(4 - v), 9, blue, sel)
    point(x, yval(v), 9, aqua, sel)
    small("End costs", 1336, 348, blue, a, 29)
    M(r"\B{x/m}", 1336, 409, 47, a)
    small("Step costs", 1336, 553, aqua, b, 29)
    M(r"\A{m}", 1336, 608, 51, b)
    num(str(round(10000 / m)), 1336, 474, blue, sel, 41)
    num(str(m), 1336, 675, aqua, sel, 41)
    r = f(u, 4.31, 4.63)
    disc(x, yval(v), 21 + 4 * cos(t * 3), gold, r, 2.5)
    point(x, yval(v), 8, gold, r)
    small("Logarithmic axes", 1336, 787, muted, 1, 23)


def error(u, t):
    chapter("06    WHY ONE HALF?")
    title("Keeping all four costs small", 136, 57)
    a = f(u, 0.04, 0.43)
    d = f(u, 1.97, 2.53)
    M(
        r"\D{x^{C\varepsilon}}\left(\ \B{\frac{x}{m}}\ +\ \A{m}\ +\ \V{\frac{xm}{k}}\ +\ \Y{\frac{k}{n^2}}\ \right)",
        800,
        295,
        64,
        a * (1 - f(d, 0, 0.47)),
    )
    small("m lifts", 391, 454, aqua, f(u, 0.1, 0.43) * (1 - f(d, 0, 0.47)), 33)
    small("Rank k", 800, 454, iris, f(u, 0.33, 0.72) * (1 - f(d, 0, 0.47)), 33)
    small("n columns", 1211, 454, gold, f(u, 0.48, 0.91) * (1 - f(d, 0, 0.47)), 33)
    M(
        r"\A{m\approx x^{1/2}}\qquad\V{k\approx x^{9/2}}\qquad\Y{n\approx x^2}",
        800,
        560,
        49,
        f(u, 0.91, 1.27) * (1 - f(d, 0, 0.47)),
    )
    M(
        r"\B{x^{1/2}}+\A{x^{1/2}}+\V{x^{-3}}+\Y{x^{1/2}}",
        800,
        702,
        53,
        f(u, 1.31, 1.64) * (1 - f(d, 0, 0.47)),
    )
    small(
        "Exponents shown up to small adjustments",
        800,
        792,
        muted,
        f(u, 1.41, 1.79) * (1 - f(d, 0, 0.47)),
        25,
    )
    if d > 0.48:
        d = f(d, 0.48, 1)
        for j, lab in enumerate(["Actual balance", "What if the cost were quadratic?"]):
            xx = 430 + 732 * j
            small(lab, xx, 266, aqua if j == 0 else coral, d, 31)
            if j == 0:
                M(r"\frac{x}{m}=\A m", xx, 412, 61, d)
                M(r"m=x^{1/2}", xx, 569, 51, d)
                M(r"\A{\text{cost}\ \asymp\ x^{1/2}}", xx, 709, 49, d)
            else:
                M(r"\frac{x}{m}=\R{m^2}", xx, 412, 61, d)
                M(r"m=x^{1/3}", xx, 569, 51, f(u, 2.55, 2.7))
                M(r"\R{\text{cost}\ \asymp\ x^{2/3}}", xx, 709, 49, f(u, 2.63, 2.84))
        seg(795, 252, 795, 751, grid, 2, d)


def signs(u, t):
    chapter("07    RETURNING TO ALL PRIMES")
    title("Undoing the prime filters", 132, 58)
    d = f(u, 1.81, 2.23)
    if d < 1:
        # q=11, d=1319, N=16, prime entries of I.27
        for i, nums in enumerate(
            [["17", "13, 29, 61", "–", "41"], ["47", "–", "37, 59", "23"]]
        ):
            y = 367 + 127 * i
            small(["−1", "+1"][i], 219, y, muted, 1 - d, 31)
            for j, s in enumerate(nums):
                x = 428 + 281 * j
                k = clamp(1 - abs(j - 3 * f(u, 0.98, 1.86))) if i == 1 else 0
                rect(x - 134, y - 58, 268, 116, gold, 0.17 * k * (1 - d))
                num(
                    s,
                    x,
                    y,
                    tween(fg, gold, k),
                    f(u, 0.1 + j * 0.07, 0.43 + j * 0.07) * (1 - d),
                    33,
                )
                if i == 0:
                    small("±" + str(2 * j + 1), x, 251, blue, 1 - d, 28)
        for i in range(3):
            seg(150, 304 + i * 127, 1413, 304 + i * 127, grid, 2, 1 - d)
        for i in range(5):
            seg(287 + i * 281, 222, 287 + i * 281, 557, grid, 2, 1 - d)
        M(r"\chi_q", 219, 251, 36, 1 - d)
        small(
            "Example   ·   filtered primes up to 61, grouped modulo 16",
            800,
            646,
            muted,
            1 - d,
            30,
        )
        small("q = 11      d = 1319", 800, 728, muted, 1 - d, 27)
    M(r"(1+\B{\chi_q})(1-\Y{\chi_d})", 800, 272, 65, d)
    small(
        "Quadratic characters give signs away from q and d.",
        800,
        376,
        muted,
        span(u, 2.11, 3.89),
        28,
    )
    M(r"=\A{1}+\B{\chi_q}-\Y{\chi_d}-\V{\chi_q\chi_d}", 800, 497, 66, f(u, 2.61, 2.96))
    M(
        r"\A{G(x)}+\B{G_{\chi_q}(x)}-\Y{G_{\chi_d}(x)}-\V{G_{\chi_q\chi_d}(x)}",
        800,
        643,
        52,
        f(u, 3.04, 3.43),
    )
    seg(521, 709, 1333, 709, muted, 2, f(u, 3.45, 3.69), f(u, 3.45, 3.69))
    small("Three controlled corrections", 935, 754, muted, span(u, 3.48, 4.61), 29)
    M(r"\A{G(x)\leq x^{1/2+\varepsilon}}", 800, 784, 47, f(u, 4.54, 4.83))


def mellin(u, t):
    chapter("08    RULING OUT CANCELLATION")
    title("Can a zero hide?", 139)
    b = f(u, 0.83, 1.29)
    d = f(u, 1.88, 2.29)
    xs = np.linspace(0, 1, 550)
    X = 157 + 1282 * xs
    if b < 1:
        h = 159 * xs + 14
        y1 = h * np.cos(36 * xs)
        y2 = -h * np.cos(36 * xs + 0.08 + xs)
        curve(X, 466 - y1, blue, 3.3, 1 - b, f(u, 0, 0.47))
        curve(X, 466 - y2, gold, 3.3, 1 - b, f(u, 0.07, 0.58))
        curve(X, 466 - y1 - y2, fg, 5, 1 - b, f(u, 0.24, 0.8))
    M(
        r"F(s)=\int_1^\infty \B{G(x)}\,x^{-s-1}\,dx",
        800,
        281,
        57,
        b * (1 - f(d, 0, 0.48)),
    )
    M(
        r"=-\frac{\Y{\zeta^\prime(s)}}{\Y{\zeta(s)}\,s(s-1)}-\frac{1}{(s-1)^2}+\frac{1+\gamma}{s-1}",
        800,
        465,
        51,
        f(u, 1.2, 1.55) * (1 - f(d, 0, 0.48)),
    )
    M(
        r"\Y{\zeta(\rho)=0}\quad\Longrightarrow\quad\R{\text{pole of }F\text{ at }\rho}",
        800,
        656,
        49,
        f(u, 1.44, 1.78) * (1 - f(d, 0, 0.48)),
    )
    small(
        "The integral starts in Re(s) > 1.  The formula continues it into the strip.",
        800,
        778,
        muted,
        f(u, 1.29, 1.63) * (1 - f(d, 0, 0.48)),
        25,
    )
    if d > 0.5:
        d = f(d, 0.5, 1)
        M(r"u=\log x\qquad K_j(u)=\frac{u^j e^{-\sigma u}}{j!}", 800, 279, 47, d)
        a = f(u, 2.15, 2.95)
        # Normalized rescaled derivative kernels. u ranges from 0 to 2.5 U.
        v = xs * 2
        j = 5 + 145 * a
        y = 677 - 263 * np.exp(j * (np.log(v + 1e-15) + 1 - v))
        rect(157 + 1282 * 0.4, 384, 1282 * 0.2, 293, aqua, 0.12 * d)
        seg(157, 677, 1439, 677, gray, 2, d)
        for i, L in enumerate(["log Y", "1.5 log Y"]):
            xx = 157 + 1282 * (0.4 + 0.2 * i)
            seg(xx, 387, xx, 677, aqua, 2, d)
            small(L, xx, 724, aqua, d, 27)
        curve(X, y, gold, 4, d, 1, True)
        small("Weight rescaled to peak at 1", 800, 792, muted, d, 26)


def pole(u, t):
    chapter("08    RULING OUT CANCELLATION")
    b = f(u, 0.83, 1.23)
    d = f(u, 1.86, 2.18)
    if d < 1:
        M(r"|g|+g=2\A{\max(g,0)}", 800, 170, 66, 1 - f(d, 0, 0.48))
        xs = np.linspace(0, 1, 450)
        X = 156 + 1290 * xs
        y = 72 * np.cos(29 * xs + 1.3) + 26 * np.sin(46 * xs)
        seg(156, 439, 1446, 439, gray, 2, 1 - f(d, 0, 0.48))
        curve(X, 439 - y, blue, 3, (1 - f(d, 0, 0.48)) * 0.6)
        curve(X, 439 - y - f(u, 0.26, 0.84) * abs(y), aqua, 4.5, 1 - f(d, 0, 0.48))
        M(
            r"\left|A_j(\sigma+it)\right|+A_j(\sigma)\ \leq\ 2\!\int_0^\infty\!\A{G_+(e^u)}\,K_j(u)\,du",
            800,
            625,
            47,
            b * (1 - f(d, 0, 0.48)),
        )
        M(r"\D{A_j(s)=(-1)^j F^{(j)}(s)/j!}", 800, 767, 37, b * (1 - f(d, 0, 0.48)))
    if d > 0.50:
        d = f(d, 0.5, 1)
        title("One pole dominates", 135, 57, d)
        seg(652, 221, 652, 705, gold, 2, d, 1, (5, 6))
        seg(324, 646, 1343, 646, muted, 2, d)
        small("Re(s)", 1378, 672, muted, d, 25)
        small("θ = ½ + ε", 647, 740, gold, d, 28)
        seg(1031, 215, 1031, 642, grid, 2, d)
        k = f(u, 2.06, 2.83)
        y = 646 - 238 * k
        pts = [(833, 408), (596, 541), (535, 308), (701, 218)]
        for i, (X, Y) in enumerate(pts):
            for side in [-1, 1]:
                seg(X - 8, Y + side * 8, X + 8, Y - 8 * side, coral, 4, d)
        # A tuner in each open band is chosen with an isolated nearest pole.
        X, Y = pts[0]
        r = math.hypot(1031 - X, y - Y)
        disc(1031, y, r, blue, 0.58 * d * f(k, 0.29, 0.92), 2)
        seg(X, Y, 1031, y, blue, 3, d)
        point(1031, y, 8, blue, d)
        M(r"\B{\sigma+it}", 1120, y - 41, 33, d)
        M(r"\R{\rho}", X - 37, Y - 31, 43, d)
        M(r"\B{d}", 929, (y + Y) / 2 - 29, 42, d)
        M(r"\D{\sigma}", 1031, 688, 40, d)
        small("Schematic pole locations", 319, 742, muted, d, 23)
        M(
            r"\B{d^{-j}}\quad\gg\quad\D{r^{-j}}\qquad(d<r,\ j\to\infty)",
            1035,
            790,
            43,
            f(u, 3.1, 3.54),
        )


def squeeze(u, t):
    chapter("08    RULING OUT CANCELLATION")
    h = f(u, 0.89, 1.52)
    q = f(u, 1.41, 1.89)
    x0 = 310
    x1 = 1290
    y0 = 694
    y1 = 224
    rect(x0, y1, x1 - x0, y0 - y1, blue, 0.037)
    for i in range(11):
        seg(x0 + 98 * i, y0, x0 + 98 * i, y1, grid, 1, 0.53)
    for i in range(6):
        seg(x0, y0 - 94 * i, x1, y0 - 94 * i, grid, 1, 0.45)
    border = 800 + 283 * (1 - h)
    rect(border, y1, x1 - border, y0 - y1, aqua, 0.145 * f(u, 0, 0.59))
    rect(800 - 490 * q, y1, 490 * q, y0 - y1, aqua, 0.145)
    seg(border, y1, border, y0, gold, 3, 1 - h)
    seg(800, y1, 800, y0, blue, 4)
    seg(x0, y1, x0, y0, gray, 2)
    seg(x1, y1, x1, y0, gray, 2)
    for i, lab in enumerate(["0", "½", "1"]):
        num(lab, x0 + 490 * i, 733, fg, 1, 32)
    small("No zeros", 1038, 453, aqua, f(u, 0.35, 0.76) * (1 - f(u, 1.91, 2.22)), 34)
    small("No zeros", 551, 453, aqua, q * (1 - f(u, 1.91, 2.22)), 34)
    M(r"\operatorname{Re}(s)>\Y{\tfrac12+\varepsilon}", 800, 134, 55, 1 - h)
    M(
        r"\rho\ \longleftrightarrow\ 1-\overline{\rho}",
        800,
        134,
        50,
        h * (1 - f(u, 1.93, 2.27)),
    )
    M(r"\B{\operatorname{Re}(\rho)=\tfrac12}", 800, 134, 58, f(u, 1.93, 2.28))
    for i, r in enumerate(D["zeros"][:5]):
        point(800, 694 - 13.6 * r, 9, gold, f(u, 1.78 + i * 0.1, 2.12 + i * 0.1))
    small("The critical strip", 800, 805, muted, 1, 27)


def coda(u, t):
    a = f(u, 0.82, 1.26)
    b = f(u, 1.87, 2.28)
    M(r"\Y{7\cdot11}\ \mid\ \binom{12}{6}", 800, 379 - 170 * a, 80, 1 - b)
    chain(247, 530 - 125 * b, 7, 184, a, f(u, 1, 2.19) * 6)
    small("Divisibility and size", 800, 707, muted, a * (1 - b), 34)
    title("Why one half?", 177, 90, b)
    M(r"m\approx x^{\Y{1/2}}", 431, 629, 71, f(u, 2.18, 2.55))
    M(r"\operatorname{Re}(\rho)=\Y{\tfrac12}", 1171, 629, 71, f(u, 2.48, 2.84))
    arrow(664, 629, 908, 629, gold, 3, b, f(u, 2.40, 2.7))
    small("Length of the chain", 431, 757, muted, f(u, 2.18, 2.55), 31)
    small("Location of the zeros", 1171, 757, muted, f(u, 2.48, 2.84), 31)


def credits(u, t):
    title("Further reading", 149, 70)
    for j, (heading, ln) in enumerate(
        [
            (
                "Levent Alpöge",
                "Announcement and original Lean release   ·   20 November 2026",
            ),
            (
                "Michael O. Rubinstein’s Waterloo project",
                "Guide to the original proof, version 2   ·   Part I and Part II, §1",
            ),
            (
                "Lean FRO and the Mathlib Initiative",
                "Lean verification of the Riemann Hypothesis   ·   21 November 2026",
            ),
        ]
    ):
        y = 279 + 154 * j
        text(heading, 800, y, 42, aqua, 1, serif)
        small(ln, 800, y + 59, fg, 1, 29)
    seg(408, 730, 1192, 730, grid, 2, 1, f(u, 0.02, 0.48))
    small(
        "Visual inspiration from 3Blue1Brown    ·    Synthetic voice by Kokoro",
        800,
        791,
        muted,
        1,
        25,
    )


scenes += [balance, error, signs, mellin, pole, squeeze, coda, credits]
if __name__ == "__main__":
    main(scenes)
