### English narration
The local narration engine is Kokoro 82M v1.0, using the American English voice `af_heart`. It synthesizes spoken text. Names use approximate English pronunciations, with overrides in `speak.py`.

Run the commands below from the directory containing `speak.py`, using Python 3.12. The [model and voices](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) require about 354 MB to download. The model is released under the [Apache 2.0 license](https://huggingface.co/hexgrad/Kokoro-82M). You can skip setup if you are using the supplied audio directly.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install kokoro-onnx==0.6.1 soundfile==0.14.0
curl -fL -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -fL -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
.venv/bin/python speak.py ../film/script.txt wavdir --speed 0.98
```

The published render used a speed of 0.98 except for 059.wav, which used 0.99. See [the original manifest](full/manifest.json) for per-clip settings. The script accepts one utterance per line or a UTF-8 JSON array of strings. It writes numbered WAV files, starting at `000.wav`, and records their lengths in `wavdir/manifest.json`. It reuses matching audio unless you add `--force`. When editing text, write numbers and formulas in spoken English and put individual letters in separate words. Speech generation can produce slight variations across runs, so update visual timing from the rendered lengths.
