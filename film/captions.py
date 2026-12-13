"""Generate English and Brazilian Portuguese subtitles for Why one half?"""

import json
import re
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT.parent / "output"
# Phrase boundaries in the two transcripts. Numbering starts at 1.
# Each value is the last word of a cue, in sequence from left to right.
CUTS = {
    5: ("upstairs.", "numerador."),
    7: ("people", "pessoas"),
    8: ("n.", "n."),
    10: ("sum. primes,", "soma. inteiro,"),
    11: ("into", "entender"),
    12: ("teams", "Mathlib"),
    13: ("case,", "zeta"),
    14: ("function.", "Riemann."),
    15: ("factorization", "única"),
    16: ("factors. 3.", "fatores. 3."),
    17: ("strip,", "faixa,"),
    18: ("line.", "central."),
    19: ("zero.", "zero."),
    22: ("integers.", "inteiros."),
    23: ("2.", "um."),
    24: ("appear", "logarítmica"),
    25: ("right.", "direita."),
    26: ("zero.", "zero."),
    27: ("this.", "assim."),
    28: ("predictable.", "previsível."),
    30: ("wiggles", "zeta,"),
    31: ("in,", "pares,"),
    32: ("formula,", "explícita,"),
    33: ("it.", "it."),
    34: ("size.", "amplitude."),
    35: ("cancel.", "anular."),
    37: ("out.", "queira."),
    38: ("us.", "sentido."),
    41: ("multiplicity", "multiplicidade"),
    42: ("fields.", "finitos."),
    43: ("factors. another,", "repetidos. inteiros,"),
    45: ("27.", "27."),
    47: ("lattice.", "quadrado,"),
    49: ("series.", "potências."),
    50: ("things,", "contagens"),
    52: ("matrix. series", "matriz. especial"),
    53: ("functions.", "funções."),
    54: ("guide.", "Rubinstein."),
    55: ("integer.", "inteiro."),
    56: ("factors,", "fatores,"),
    57: ("divisibility.", "divisibilidade."),
    58: ("guarantee.", "parecida."),
    59: ("power,", "primo."),
    60: ("weight.", "evidência."),
    61: ("accumulate.", "primos."),
    62: ("job.", "trabalho."),
    63: ("vectors,", "vetores"),
    64: ("map.", "aplicação."),
    65: ("denominators space.", "denominadores chegada."),
    66: ("together?", "encadear?"),
    67: ("ends. times,", "pontas. vezes,"),
    70: ("100.", "100."),
    71: ("dimensions", "dimensões"),
    72: ("parameters", "preserva"),
    73: ("matters.", "importa."),
    74: ("primes.", "primos."),
    75: ("remainders,", "restos"),
    76: ("remain.", "aritméticos."),
    77: ("everything.", "tudo."),
    78: ("carefully, small.", "auxiliares correções."),
    79: ("waves.", "ondas."),
    80: ("function. pole,", "complexa. polo,"),
    81: ("weight", "integral"),
    82: ("helps.", "ajuda."),
    83: ("integral.", "ponderada."),
    84: ("right,", "direita,"),
    85: ("bound.", "limite."),
    87: ("middle,", "central"),
    90: ("lifts", "teta"),
    91: ("twice. chain,", "vezes. cadeia"),
}


def lines(name):
    return [
        line.strip() for line in (ROOT / name).read_text().splitlines() if line.strip()
    ]


def segment(text, ends):
    words = text.split()
    chunks = []
    for pivot in ends.split():
        k = words.index(pivot) + 1
        chunks.append(" ".join(words[:k]))
        words = words[k:]
    chunks.append(" ".join(words))
    return chunks


# Keep short grammatical and mathematical units together at the line break.
PREFERRED = {
    "How many ways": "choose",
    "De quantas formas": "escolher",
    "Why does that": "answer",
    "Por que esse": "número",
    "Every prime between": "2n",
    "Todo primo entre": "2n",
    "and see why": "root",
    "e ver por": "surge",
    "For instance, the": "12",
    "O termo de": "exemplo,",
    "É a primeira": "positiva",
    "The Riemann hypothesis": "says",
    "A hipótese de": "diz",
    "Como contar primos": "primos",
    "Vamos chamar o": "resto",
    "using just the": "pairs",
    "We’ll come back": "how",
    "In general, divide": "degree",
    "Em geral, o": "grau",
    "Count the dots": "circle",
    "Sua derivada de": "17",
    "Take the derivative": "a,",
    "And chaining the lifts": "lifts",
    "We also need": "measure",
    "The proof compares": "measurements",
    "A prova compara": "medidas",
    "Em geral, eles": "equilibram",
    "By choosing the": "choosing",
    "the proof keeps": "keeps",
    "So for every": "ε,",
    "Começamos com": "11",
}

weak = set(
    """a the an of this for to and where its that their one is will was every if our would as how are at we by or it’s they about those could in both
de em no na é do da dos das com e o um uma as os para que esse essa deste desta seus suas seus duas ele seu ou sua pelo pela se até uma cada todo só ao como entre a mas nos também""".split()
)
strong = set(
    "and when that where while but so if how before to as than which from for why e quando que mas como por para se onde enquanto com pois".split()
)


def wrap(text):
    if len(text) <= 42:
        return text
    for prefix, pivot in PREFERRED.items():
        if text.startswith(prefix):
            before, after = segment(text, pivot)
            if max(len(before), len(after)) <= 42:
                return before + "\n" + after
    options = []
    for m in re.finditer(" ", text):
        a, b = text[: m.start()], text[m.end() :]
        if max(len(a), len(b)) > 42:
            continue
        last, first = a.split()[-1].lower(), b.split()[0].lower()
        cost = 0.17 * abs(len(a) - len(b)) + 0.1 * max(len(a) - len(b), 0)
        cost += 7 * (last in weak) - 4 * (first in strong)
        cost -= 10 * (a[-1] in ".?!") + 5 * (a[-1] == ",")
        cost += 10 * (
            first in {"+", "it.", "ε),", "1/2)", "m²,"}
            or last in {"+", "log", "michael", "levent"}
        )
        options.append((cost, a + "\n" + b))
    if not options:
        raise ValueError(f"Caption too long: {text}")
    return min(options)[1]


def pauses(index):
    """Estimate pause midpoints from quiet 10 ms slices in the original speech."""
    f = ROOT.parent / "voice" / "full" / f"{index:03}.wav"
    if not f.exists():
        return []
    with wave.open(str(f)) as w:
        step = w.getframerate() // 100
        pcm = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float)
    rms = np.sqrt(
        np.mean(pcm[: len(pcm) // step * step].reshape(-1, step) ** 2, axis=1)
    )
    quiet = rms < 0.035 * rms.max()
    edges = np.flatnonzero(np.diff(np.r_[0, quiet, 0]))
    return [
        ((lo + hi) / 200, (hi - lo) / 100)
        for lo, hi in edges.reshape(-1, 2)
        if hi - lo >= 6 and lo > 5 and hi < len(rms) - 5
    ]


def length(text):
    # Include spoken expansion of mathematical symbols for speech-rate estimates.
    text = re.sub(r"1/2", "one half", text)
    text = re.sub(r"2/3", "two thirds", text)
    text = re.sub(r"3/4", "three quarters", text)
    text = re.sub(r"\d[\d,]*", lambda m: "NUMBER" * len(m[0].strip(",")), text)
    return sum(
        max(1, len(re.findall(r"[aeiouy]+", w.lower()))) + 0.5 for w in text.split()
    ) + 0.75 * len(re.findall("[.?,]", text))


def timings(start, end, index, english, portuguese):
    boundaries = [start]
    duration = end - start
    if len(english) > 1:
        gaps = pauses(index)
        weights = np.array([length(c) for c in english])
        widths = np.array([max(len(a), len(b)) for a, b in zip(english, portuguese)])
        mins = np.maximum(1.15, widths / 18.7 + 0.045)
        mins[-1] -= 0.12
        mins *= min(1, duration / mins.sum())
        for i, fraction in enumerate(np.cumsum(weights)[:-1] / weights.sum()):
            guess = duration * fraction
            candidates = [
                (t, min(0.63, 2.4 * w)) for t, w in gaps if abs(t - guess) < 0.72
            ]
            candidates.append((guess, 0))
            near = min(candidates, key=lambda tw: abs(tw[0] - guess) - tw[1])
            boundary = np.clip(
                start + near[0], boundaries[-1] + mins[i], end - mins[i + 1 :].sum()
            )
            boundaries.append(float(boundary))
    return boundaries + [end + 0.12]


def stamp(seconds):
    h, ms = divmod(round(seconds * 1000), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def build(times):
    en, pt = lines("en.txt"), lines("pt.txt")
    assert len(times) == len(en) == len(pt)
    cues = []
    for i, (a, b, t) in enumerate(zip(en, pt, times)):
        ca, cb = CUTS.get(i + 1, ("", ""))
        try:
            x, y = segment(a, ca), segment(b, cb)
            assert len(x) == len(y)
            edges = timings(t["start"], t["end"], i, x, y)
            for start, end, line, translation in zip(edges, edges[1:], x, y):
                cues.append((start, end, wrap(line), wrap(translation)))
        except Exception as exc:
            raise ValueError(f"Utterance {i + 1}: {a}  /  {b}") from exc
    return cues


def save(cues):
    OUTPUT.mkdir(exist_ok=True)
    for track, code in enumerate(("en", "pt-BR")):
        blocks = []
        rates = []
        for i, (start, end, *text) in enumerate(cues):
            if i + 1 < len(cues):
                end = min(end, cues[i + 1][0] - 0.045)
            assert end > start
            rates.append(len(text[track]) / (end - start))
            blocks.append(f"{i + 1}\n{stamp(start)} --> {stamp(end)}\n{text[track]}\n")
        out = OUTPUT / f"Why-one-half.{code}.srt"
        out.write_text("\n".join(blocks), encoding="utf-8")
        print(
            f"{out.name}  {len(cues)} cues, median {np.median(rates):.1f}, max {max(rates):.1f} chars/s"
        )


if __name__ == "__main__":
    save(build(json.loads((ROOT / "times.json").read_text())))
