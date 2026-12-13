# Why one half?

An animated introduction to the November 2026 Alpöge–Claude proof, for students comfortable with complex numbers, calculus and elementary linear algebra.

## Where to start

- The script, English captions and Brazilian Portuguese captions are in film/script.txt, film/en.txt and film/pt.txt. Each line is one spoken utterance. A blank line starts a new scene.
- film/scenes.py draws the animations with Cairo and LaTeX. The argument u advances by one per spoken utterance. The argument t measures seconds in the scene.
- film/data.py computes the zeta values and prime sums, and film/data.npz contains the results. Run the script again only to change the data.
- voice/full contains finished, frame-timed synthetic English narration. voice/VOICE.md describes optional local synthesis. The full film can be rendered offline with the supplied WAVs after installing dependencies.
- notes/guide.tex is the source of the two-page reference guide. Run pdflatex twice inside notes to typeset it.
- The animation is original. The visual reference is Grant Sanderson’s 3Blue1Brown lesson at https://www.3blue1brown.com/lessons/zeta . The reference footage is not part of this project.

## Rebuild

Use Python 3.12 with Cairo, FFmpeg, pdflatex, the LaTeX standalone and amsmath packages, and the Open Sans, P052 and DejaVu Sans Mono fonts. The reference render used Linux. From the extracted directory run the following commands.

~~~sh
python -m pip install -r requirements.txt
python film/scenes.py --short
python film/scenes.py --render
python film/captions.py
python film/sound.py
python film/assemble.py
~~~

The first scenes command writes a sample from each scene to film/test. Select scenes by number, for example `python film/scenes.py 5 8 13 --at 1.5`. The full render uses 1920 × 1080 pixels at 24 frames per second. Chapter offsets and captions follow the segment durations in voice/full/manifest.json. Changing the number of utterances or editing wording at subtitle boundaries requires editing the scene code or film/captions.py. The final MP4 and SRT files appear in output.

## Scope and sources

The film follows the original zeta argument via the University of Waterloo project. The November 25 rewrite uses a different prime filter. The derivative example is a model. The slope inequality, estimates controlling denominators and rank, and bounds on auxiliary character sums enter as results. The film sketches the proof strategy and does not reproduce the full Lean verification.

The graph in the zero-pair scene uses the constant log(2π) and up to 80 conjugate pairs. It omits the small correction from the trivial zeros. The real prime calculation uses the defining smoothed sum directly. The critical-line animation traces ζ(1/2 + it) up to t = 34. The title graphic uses rotated and scaled copies of the same path for decoration. The off-line zero, error-bound illustration and poles are schematic.

### Further reading

- https://alpo.ge/remark.pdf
- https://github.com/leanprover-community/riemann-hypothesis/tree/original/src
- https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf
- https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- https://math.mit.edu/~drew/grh/

## Prepare the public editions

The render above creates the 9 min 54 s master. To generate both editions with the AI disclaimer, first encode the smaller copy from that master. The following step adds the same nine seconds to the two videos, the two subtitle tracks and every chapter. It checks the packet hashes and timing of the original content. FFmpeg needs libx264, AAC, drawtext and ffprobe.

~~~sh
ffmpeg -i output/Why-one-half.mp4 -map 0:v:0 -map 0:a:0 -map 0:s:0 -map 0:s:1 \
  -map_chapters 0 -vf "fps=18,scale=960:540:flags=bicubic" -c:v libx264 \
  -preset veryfast -crf 23 -pix_fmt yuv420p -c:a aac -b:a 64k -ac 1 \
  -movflags +faststart -c:s copy output/mobile.mp4
python film/prepend_slate.py output/Why-one-half.mp4 output/mobile.mp4 --out docs/assets
for lang in en pt-BR; do
  ffmpeg -y -i "docs/assets/Why-one-half.$lang.srt" "docs/assets/$lang.vtt"
done
~~~

The website is in `docs/`. The source-only ZIP omits the two MP4s. The complete project archive already contains the expanded source files. Run `python film/package_source.py` to restore the source download button for a local copy of the website or to refresh the bundle after editing the project.
