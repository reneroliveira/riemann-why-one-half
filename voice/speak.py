"""Synthesize English sentences locally. Run with the script's Python environment.

    .venv/bin/python speak.py lines.json wav_dir [--voice af_heart] [--speed 0.94]

lines.json is an array of strings (or a text file with one utterance per line).
Each creates a separate numbered mono 24 kHz WAV starting with 000.wav.
See manifest.json for phonemes and lengths in seconds. Add pauses between
utterances during editing. Inputs can include custom IPA in [square brackets].
"""

import argparse
import json
import os
import re
import time
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
import onnxruntime as rt
import soundfile as sf
from kokoro_onnx import Kokoro

ROOT = Path(__file__).resolve().parent
# English approximations. eSpeak would otherwise say e.g. "ALP-urge".
NAMES = {
    "Levent": "lɛvˈɛnt",
    "Alpöge": "ˌɑːlpˈɜːɡɛ",
    "Alpoge": "ˌɑːlpˈɜːɡɛ",
    "Riemann": "ɹˈiːmən",
    "Stepanov": "stɛpˈɑːnɔːf",
    "Dirichlet": "dˈɪɹɪʃlˌeɪ",
    "Bombieri": "bɔːmbjˈɛɹi",
    "Dedekind": "dˈɛdəkˌɪnd",
    "Weil": "vˈeɪ",
    "Cauchy": "kˈoʊʃi",
    "Frobenius": "fɹoʊbˈiːniəs",
    "Hadamard": "ˌɑːdəmˈɑːɹ",
    "Chebyshev": "tʃɛbɪʃˈɛf",
    "Hasse": "hˈɑːsə",
    "Möbius": "mˈoʊbiəs",
    "Kronecker": "kɹˈoʊnɛkɚ",
    "Galois": "ɡælwˈɑː",
    "Legendre": "ləʒˈɑːndɹə",
    "Landau": "lˈændaʊ",
    "Rubinstein": "ɹˈuːbɪnstˌaɪn",
    "n-th": "ˈɛnθ",
    "nth": "ˈɛnθ",
}


def phonemize(t, text):
    text = text.replace("’", "'").replace("–", " — ")
    # Substituting a recognizable neutral noun before conversion preserves
    # the punctuation, spacing and sentence stress of neighboring words.
    overrides = []

    def protect(m):
        if m[1]:
            overrides.append(m[1])
        else:
            sound = NAMES[m[2]]
            if m[3]:
                sound += "s" if sound.endswith(("f", "t", "k")) else "z"
            overrides.append(sound)
        return "Zucchini"

    clean = re.sub(
        r"\[([^]]+)\]|\b(" + "|".join(map(re.escape, NAMES)) + r")('s)?\b",
        protect,
        text,
    )
    phonemes = t.phonemize(clean)
    if overrides:
        token = t.phonemize("Zucchini")
        if phonemes.count(token) != len(overrides):
            raise ValueError(f"Could not place pronunciation in {text!r} ({phonemes})")
        for replacement in overrides:
            phonemes = phonemes.replace(token, replacement, 1)
    return phonemes


def level(audio, sr):
    # Keep ~40 ms before the first word and ~80 ms past the last phoneme.
    peak = np.max(np.abs(audio))
    assert np.isfinite(peak) and peak > 1e-3
    hits = np.flatnonzero(np.abs(audio) > 0.002 * peak)
    audio = audio[max(0, hits[0] - int(0.04 * sr)) : hits[-1] + int(0.08 * sr)].copy()
    ramp = np.linspace(0, 1, int(0.005 * sr))
    audio[: len(ramp)] *= ramp
    audio[-len(ramp) :] *= ramp[::-1]
    rms = np.sqrt(np.mean(audio**2))
    audio *= min(0.86 / peak, 0.098 / rms)
    return audio


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("lines", type=Path)
    p.add_argument("output_dir", type=Path)
    p.add_argument("--voice", default="af_heart")
    p.add_argument("--speed", type=float, default=0.94)
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--force", action="store_true")
    args = p.parse_args()
    raw = args.lines.read_text(encoding="utf-8")
    lines = (
        json.loads(raw)
        if raw.lstrip().startswith("[")
        else [i.strip() for i in raw.splitlines() if i.strip()]
    )
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    opt = rt.SessionOptions()
    opt.intra_op_num_threads = args.threads
    opt.inter_op_num_threads = 1
    opt.add_session_config_entry("session.intra_op.allow_spinning", "0")
    model = rt.InferenceSession(
        str(ROOT / "kokoro-v1.0.onnx"),
        sess_options=opt,
        providers=["CPUExecutionProvider"],
    )
    engine = Kokoro.from_session(model, str(ROOT / "voices-v1.0.bin"))
    manifest = out / "manifest.json"
    previous = json.loads(manifest.read_text()) if manifest.exists() else []
    records = []
    start = time.monotonic()
    for i, line in enumerate(lines):
        ipa = phonemize(engine.tokenizer, line)
        path = out / f"{i:03d}.wav"
        spec = dict(
            text=line, phonemes=ipa, voice=args.voice, speed=args.speed, file=path.name
        )
        if (
            path.exists()
            and i < len(previous)
            and not args.force
            and all(previous[i].get(k) == v for k, v in spec.items())
        ):
            spec["duration"] = previous[i]["duration"]
        else:
            wav, rate = engine.create(
                ipa, voice=args.voice, speed=args.speed, is_phonemes=True
            )
            audio = level(wav, rate)
            sf.write(path, audio, rate, subtype="PCM_16")
            spec["duration"] = len(audio) / rate
        records.append(spec)
        manifest.write_text(json.dumps(records, ensure_ascii=False, indent=2))
        print(f"{path.name}  {spec['duration']:6.2f}s  {line}", flush=True)
    print(
        f"{sum(r['duration'] for r in records):.2f}s of speech in {time.monotonic() - start:.2f}s"
    )


if __name__ == "__main__":
    main()
