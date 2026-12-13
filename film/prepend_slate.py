#!/usr/bin/env python3
"""Prepare public copies of the full and mobile editions of Why one half?

Requirements: Python 3.10+, FFmpeg with libx264, AAC, drawtext and ffprobe.
Install the Open Sans and P052 fonts to match the film.

    python prepend_slate.py full.mp4 mobile.mp4 --out release

Use the two original cuts, with their embedded English and Portuguese captions.
The output directory must be separate from the input files. Only the new
opening, its silence and the updated subtitles need encoding.
"""

import argparse
import json
from fractions import Fraction
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

SECONDS = 9
TITLE = "A personal mathematics experiment"
ENGLISH = [
    TITLE,
    "This video was produced entirely with AI.",
    "I have not independently verified any claims or results.",
    "I make no claim that the proof is correct.",
]
PORTUGUESE = [
    "Um experimento pessoal de matemática",
    "Este vídeo foi produzido inteiramente com IA.",
    "Não verifiquei por conta própria nenhuma afirmação ou resultado.",
    "Não afirmo que a demonstração esteja correta.",
]
STEM = "Why-one-half"
TIMESTAMP = re.compile(r"(\d\d):(\d\d):(\d\d),(\d\d\d)")


def run(*args):
    return subprocess.check_output([str(x) for x in args], encoding="utf-8")


def ffmpeg(*args):
    return run("ffmpeg", "-v", "error", "-nostdin", "-y", *args)


def probe(file):
    return json.loads(
        run(
            "ffprobe",
            "-v",
            "error",
            "-of",
            "json",
            "-show_streams",
            "-show_data",
            "-show_chapters",
            file,
        )
    )


def captions(file, index):
    return ffmpeg("-i", file, "-map", f"0:s:{index}", "-f", "srt", "-").strip()


def shift(match):
    h, m, s, ms = map(int, match.groups())
    m, s = divmod(m * 60 + s + SECONDS, 60)
    h, m = divmod(h * 60 + m, 60)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def updated_captions(original, lines):
    cues = [
        f"00:00:00,000 --> 00:00:03,600\n{lines[0]}\n{lines[1]}",
        "00:00:03,600 --> 00:00:06,700\n"
        + lines[2]
        .replace("verified any", "verified\nany")
        .replace("própria nenhuma", "própria\nnenhuma"),
        "00:00:06,700 --> 00:00:09,000\n" + lines[3],
    ]
    for cue in original.split("\n\n"):
        number, timeline, text = cue.split("\n", 2)
        if not number.isdigit() or len(TIMESTAMP.findall(timeline)) != 2:
            raise ValueError(f"Unexpected SRT cue {cue!r}")
        cues.append(TIMESTAMP.sub(shift, timeline) + "\n" + text)
    return "\n\n".join(f"{i}\n{cue}" for i, cue in enumerate(cues, 1))


def chapters(info):
    def millis(value):
        return SECONDS * 1000 + round(float(value) * 1000)

    return [(0, 9000, TITLE)] + [
        (millis(c["start_time"]), millis(c["end_time"]), c["tags"]["title"])
        for c in info["chapters"]
    ]


def metadata(items):
    text = (
        ";FFMETADATA1\ntitle=Why one half? A personal mathematics experiment\n"
        "comment=" + " ".join(ENGLISH[1:]) + "\n"
    )
    for start, end, name in items:
        text += f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={start}\nEND={end}\ntitle={name}\n"
    return text


def slate(stream, target):
    width, height = stream["width"], stream["height"]
    fps = Fraction(stream["avg_frame_rate"])
    if (width, height, fps) not in [(1920, 1080, 24), (960, 540, 18)]:
        raise ValueError("Expected 1080p24 or 540p18 as in the original project.")
    scale = width / 1920
    filters = [
        f"color=c=0x08121E:size={width}x{height}:rate={fps}:d={SECONDS}",
        "setsar=0",
    ]
    style = [
        ("P052", 90, 300, "F7F4E9"),
        ("Open Sans", 52, 486, "55E4CF"),
        ("Open Sans", 52, 597, "F7F4E9"),
        ("Open Sans", 52, 690, "F7F4E9"),
    ]
    for line, (font, size, y, color) in zip(ENGLISH, style):
        filters.append(
            f"drawtext=font='{font}':text='{line}':fontcolor=0x{color}:"
            f"fontsize={round(size * scale)}:x=(w-text_w)/2:y={round(y * scale)}-text_h/2"
        )
    filters += [
        "drawbox=x=iw*0.36:y=ih*0.365:w=iw*0.28:h=ih/540:c=0x355168:t=fill",
        "drawbox=x=iw*0.48:y=ih*0.364:w=iw*0.04:h=ih/270:c=0xFFD073:t=fill",
    ]
    # Match the source's AVC parameter sets and the video track timescale.
    options = ["-crf", 23]
    if width == 1920:
        options = [
            "-crf",
            16,
            "-tune",
            "animation",
            "-bf",
            2,
            "-refs",
            1,
            "-g",
            72,
            "-x264-params",
            "sliced-threads=1",
        ]
    ffmpeg(
        "-f",
        "lavfi",
        "-i",
        ",".join(filters),
        "-pix_fmt",
        "yuv420p",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        *options,
        "-video_track_timescale",
        Fraction(stream["time_base"]).denominator,
        target,
    )
    if probe(target)["streams"][0]["extradata"] != stream["extradata"]:
        raise ValueError(
            "H.264 parameters differ. Check the rendering settings and FFmpeg version."
        )


def concat_list(file, first, second):
    def quote(p):
        return "'" + str(p.resolve()).replace("'", "'\\''") + "'"

    file.write_text(
        f"file {quote(first)}\nduration {SECONDS}\nfile {quote(second)}\n",
        encoding="utf-8",
    )


def assemble(src, target, subtitles, temp):
    info = probe(src)
    video, audio = info["streams"][:2]
    if (audio["codec_name"], audio["sample_rate"], audio["channels"]) != (
        "aac",
        "48000",
        1,
    ):
        raise ValueError("Expected 48 kHz mono AAC for the input soundtrack.")
    intro = temp / "intro.mp4"
    slate(video, intro)
    vlist = temp / "video.txt"
    # Keep each side of either concatenation to one matching stream.
    picture = temp / "video.mp4"
    ffmpeg("-i", src, "-map", "0:v:0", "-map_chapters", "-1", "-c:v", "copy", picture)
    concat_list(vlist, intro, picture)
    original = temp / "audio.m4a"
    silence = temp / "silence.m4a"
    alist = temp / "audio.txt"
    ffmpeg("-i", src, "-map", "0:a:0", "-map_chapters", "-1", "-c:a", "copy", original)
    # Reserve one AAC packet (1024 samples) for the original encoder's
    # priming. Explicit concat duration keeps the splice at exactly 9 s.
    priming = 1024 / 48000
    ffmpeg(
        "-f",
        "lavfi",
        "-i",
        f"anullsrc=r=48000:cl=mono:d={SECONDS - priming:.7f}",
        "-c:a",
        "aac",
        silence,
    )
    concat_list(alist, silence, original)
    meta = temp / "chapters.ffmeta"
    items = chapters(info)
    meta.write_text(metadata(items), encoding="utf-8")
    ffmpeg(
        "-f",
        "concat",
        "-safe",
        "0",
        "-auto_convert",
        "0",
        "-i",
        vlist,
        "-itsoffset",
        f"{-priming:.7f}",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        alist,
        "-i",
        subtitles[0],
        "-i",
        subtitles[1],
        "-f",
        "ffmetadata",
        "-i",
        meta,
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-map",
        "2:s:0",
        "-map",
        "3:s:0",
        "-map_chapters",
        4,
        "-map_metadata",
        4,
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
        "-movie_timescale",
        48000,
        "-movflags",
        "+faststart",
        target,
    )
    result = probe(target)
    actual = [
        (
            round(float(c["start_time"]) * 1000),
            round(float(c["end_time"]) * 1000),
            c["tags"]["title"],
        )
        for c in result["chapters"]
    ]
    if actual != items:
        raise ValueError(f"Chapter mismatch: {actual}")
    for i, srt in enumerate(subtitles):
        if captions(target, i) != srt.read_text(encoding="utf-8").strip():
            raise ValueError(f"Caption track {i} did not round-trip")
    for index, track in enumerate(("v:0", "a:0")):
        src_stream = info["streams"][index]
        offset = int(SECONDS / Fraction(src_stream["time_base"]))
        before = packets(src, track)
        after = packets(target, track)
        if result["streams"][index]["time_base"] != src_stream["time_base"]:
            raise ValueError("Unexpected track timescale")
        expected = [(p + offset, d + offset, h) for p, d, h in before]
        if after[-len(before) :] != expected:
            raise ValueError(f"{track} packet data or timings changed in {target.name}")
        print(f"{target.name}  {track}  {len(before)} packets identical, shifted by 9s")


def packets(path, track):
    raw = run(
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        track,
        "-show_packets",
        "-show_entries",
        "packet=pts,dts,data_hash",
        "-show_data_hash",
        "sha256",
        "-of",
        "json",
        path,
    )
    return [(p["pts"], p["dts"], p["data_hash"]) for p in json.loads(raw)["packets"]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("full", type=Path)
    parser.add_argument("mobile", type=Path)
    parser.add_argument("--out", type=Path, default=Path("release"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    if any(p.resolve().parent == args.out.resolve() for p in (args.full, args.mobile)):
        parser.error("Choose an output directory separate from the inputs.")
    with TemporaryDirectory(dir=args.out) as folder:
        temp = Path(folder)
        subs = []
        for i, (language, lines) in enumerate([("en", ENGLISH), ("pt-BR", PORTUGUESE)]):
            source = captions(args.full, i)
            if captions(args.mobile, i) != source:
                raise ValueError(
                    "Caption timing or text differs between the original cuts."
                )
            srt = temp / f"{STEM}.{language}.srt"
            srt.write_text(updated_captions(source, lines) + "\n", encoding="utf-8")
            subs.append(srt)
        full = temp / f"{STEM}.mp4"
        mobile = temp / f"{STEM}-mobile.mp4"
        assemble(args.full, full, subs, temp)
        assemble(args.mobile, mobile, subs, temp)
        for item in [*subs, full, mobile]:
            item.replace(args.out / item.name)


if __name__ == "__main__":
    main()
