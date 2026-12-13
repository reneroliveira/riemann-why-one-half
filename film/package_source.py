"""Bundle the reproducible animation sources and website without the MP4 files."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
PATTERNS = [
    ".gitattributes",
    ".gitignore",
    "README.md",
    "PRODUCTION.md",
    "REFERENCES.md",
    "requirements.txt",
    "film/*.py",
    "film/*.txt",
    "film/data.npz",
    "film/times.json",
    "film/timeline.json",
    "voice/VOICE.md",
    "voice/speak.py",
    "voice/full/manifest.json",
    "voice/full/*.wav",
    "notes/guide.tex",
    "docs/.nojekyll",
    "docs/index.html",
    "docs/assets/Why-one-half-guide.pdf",
    "docs/assets/Why-one-half.*.srt",
    "docs/assets/*.vtt",
    "docs/assets/poster.jpg",
]


def main():
    target = ROOT / "docs/assets/Why-one-half-source.zip"
    with ZipFile(target, "w", compression=ZIP_DEFLATED) as archive:
        for pattern in PATTERNS:
            files = sorted(ROOT.glob(pattern))
            if not files:
                raise FileNotFoundError(pattern)
            for path in files:
                archive.write(path, Path("why-one-half") / path.relative_to(ROOT))
    print(f"{target.name}  {target.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
