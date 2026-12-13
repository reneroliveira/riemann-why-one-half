"""Verify the scene durations. Mux H.264, English AAC, two subtitle tracks and chapters."""

import json
import os
import subprocess
from pathlib import Path

import av

os.chdir(Path(__file__).resolve().parent)
groups = json.load(open("timeline.json"))
chapters = [
    (0, "The puzzle of 924"),
    (3, "Why one half?"),
    (4, "Zeta and the Euler product"),
    (6, "From prime powers to waves"),
    (10, "The one-sided bound"),
    (11, "Multiplicity and Stepanov"),
    (13, "Lattices and theta lifts"),
    (15, "Six factors of three"),
    (18, "Balancing the error terms"),
    (20, "Recovering the full prime sum"),
    (21, "Can a zero hide?"),
    (23, "The critical line"),
    (25, "Further reading"),
]
out = Path("../output")
out.mkdir(exist_ok=True)


def mux():
    files = []
    for j, (n, ss, t0) in enumerate(groups):
        name = f"renders/{j:02}.mp4"
        with av.open(name) as v:
            stream = v.streams.video[0]
            assert stream.frames == n and stream.average_rate == 24, (
                name,
                stream.frames,
                n,
            )
            assert (stream.width, stream.height) == (1920, 1080)
            packets = [(p.pts, p.dts) for p in v.demux(stream) if p.pts is not None]
            assert [k[1] for k in packets] == [512 * (i - 2) for i in range(n)]
            assert sorted(k[0] for k in packets) == [512 * i for i in range(n)]
        files.append(f"file '{name}'\nduration {n / 24:.9f}\n")
    Path("files.txt").write_text("".join(files))
    m = ";FFMETADATA1\ntitle=Why one half? The Riemann hypothesis proof by Levent Alpöge and Claude\ncomment=Undergraduate exposition of the November 2026 argument. Synthetic narration by Kokoro.\n"
    for i, (k, title) in enumerate(chapters):
        end = chapters[i + 1][0] if i + 1 < len(chapters) else len(groups)
        m += f"[CHAPTER]\nTIMEBASE=1/24\nSTART={sum(g[0] for g in groups[:k])}\nEND={sum(g[0] for g in groups[:end])}\ntitle={title}\n"
    Path("book.ffmeta").write_text(m)
    subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            "files.txt",
            "-i",
            "narration.m4a",
            "-i",
            str(out / "Why-one-half.en.srt"),
            "-i",
            str(out / "Why-one-half.pt-BR.srt"),
            "-i",
            "book.ffmeta",
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-map",
            "2:s",
            "-map",
            "3:s",
            "-map_metadata",
            "4",
            "-map_chapters",
            "4",
            "-metadata:s:a:0",
            "language=eng",
            "-metadata:s:a:0",
            "handler_name=English narration",
            "-metadata:s:s:0",
            "language=eng",
            "-metadata:s:s:0",
            "handler_name=English",
            "-metadata:s:s:1",
            "language=por",
            "-metadata:s:s:1",
            "handler_name=Português (Brasil)",
            "-disposition:s:0",
            "0",
            "-disposition:s:1",
            "0",
            "-c:v",
            "copy",
            "-c:a",
            "copy",
            "-c:s",
            "mov_text",
            "-movflags",
            "+faststart",
            str(out / "Why-one-half.mp4"),
        ],
        check=True,
    )


def mix():
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-i",
            "score.wav",
            "-af",
            "aresample=48000,volume=1.32,alimiter=limit=0.82:attack=5:release=75:level=0:latency=1",
            "-c:a",
            "aac",
            "-b:a",
            "128k",
            "narration.m4a",
        ],
        check=True,
    )


if __name__ == "__main__":
    mix()
    mux()
