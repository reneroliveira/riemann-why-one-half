> [!WARNING]
> **100% AI-generated · Personal mathematics experiment · Unverified**
>
> This video and all original project content were produced entirely with AI. I have not independently verified any of the results, proofs, explanations, or other claims presented here. I share this as a personal experiment in mathematical visualization. **I make no claim that the Riemann hypothesis has been proved, and I do not endorse the conclusions presented in the video.**
>
> The project owner identified the model as **ChatGPT 6.3 Astra**. The exact model designation could not be independently confirmed. Kokoro generated the voice. Any discussion of verification describes what the cited sources report.

# Why one half?

**[Watch the film and download all materials](https://reneroliveira.github.io/riemann-why-one-half/)** · [Reading guide](docs/assets/Why-one-half-guide.pdf) · [Detailed references](REFERENCES.md)

[![Why one half? A visual exploration of the Riemann hypothesis](docs/assets/poster.jpg)](https://reneroliveira.github.io/riemann-why-one-half/)

Why must both 7 and 11 divide the number of ways to choose six people from twelve? The film starts with that puzzle and follows an idea through an account of the November 2026 argument attributed to Levent Alpöge and Claude. How much can we learn about primes by comparing what divides an object with how large it can be?

The intended audience is a mathematics undergraduate familiar with complex numbers, calculus and matrices. The film focuses on the Riemann zeta function. It uses small matrices and lattice points to illustrate ideas from a much longer argument. Treat those examples as illustrations. The project does not independently establish the main arithmetic inequality or reproduce a Lean verification.

## Watch

Both video files include English narration, selectable English and Brazilian Portuguese subtitles, and chapter markers. The published edition opens with a nine-second disclaimer.

- [Full HD video](https://reneroliveira.github.io/riemann-why-one-half/assets/Why-one-half.mp4) and [smaller mobile version](https://reneroliveira.github.io/riemann-why-one-half/assets/Why-one-half-mobile.mp4)
- [English subtitles](https://reneroliveira.github.io/riemann-why-one-half/assets/Why-one-half.en.srt) and [Brazilian Portuguese subtitles](https://reneroliveira.github.io/riemann-why-one-half/assets/Why-one-half.pt-BR.srt)
- [Complete project ZIP](https://github.com/reneroliveira/riemann-why-one-half/archive/refs/heads/main.zip) and [source code with narration clips](https://reneroliveira.github.io/riemann-why-one-half/assets/Why-one-half-source.zip)
- [Narration script](film/script.txt) and [numerical plot calculations](film/data.py)

| Start | Topic |
| --- | --- |
| 00:09 | Why 7 and 11 divide 924 |
| 01:21 | Zeta and the product over primes |
| 02:05 | Prime powers and waves from zeta zeros |
| 03:59 | Stepanov’s idea of multiplicity |
| 04:49 | Counting lattice points and modeling theta lifts |
| 07:03 | Why the terms x/m and m balance at m = √x |
| 08:28 | How a one-sided bound is used to address cancellation |
| 09:19 | The critical line and symmetry |

## Sources used for the film and guide

The film follows the original November argument. The shorter rewrite provides context for the reading guide. The [annotated bibliography](REFERENCES.md) maps examples to sections, equations and Lean files.

1. Levent Alpöge, [November 20 announcement](https://alpo.ge/remark.pdf), especially pages 1 and 3–4. The [original Lean source](https://github.com/leanprover-community/riemann-hypothesis/tree/original/src) includes the [statements](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Statements.lean) and [main theorems](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Main.lean).
2. Michael O. Rubinstein’s [University of Waterloo project](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/), [*The Alpöge–Claude proof of the Riemann hypothesis explained for the Riemann zeta function*](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf), version 2. This working guide is the film’s main mathematical source. It quotes the central inequality (M) from the formal development.
3. Lean FRO and the Mathlib Initiative, [*Lean verification of the Riemann Hypothesis*](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/), and Andrew Sutherland’s [MIT verification records](https://math.mit.edu/~drew/grh/). The video attributes the reported checks to their authors.
4. Luke Sernau and collaborators, [shortened Lean development](https://github.com/lsernau/grh-lean), the [Lean reading guide](https://github.com/leanprover-community/riemann-hypothesis/blob/main/GUIDE.md), and Michael O. Rubinstein, [*An outline of the shortened proof of the Riemann Hypothesis*](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf).
5. Grant Sanderson, [3Blue1Brown’s lesson on the zeta function](https://www.3blue1brown.com/lessons/zeta/) and [original video](https://www.youtube.com/watch?v=sD0NjbwqlYw). The lesson and its published clips inspired the visual presentation. All animations here are original.

## Related papers on arXiv

These readings were added while preparing the repository. Their inclusion does not imply peer review or endorsement.

| Paper | What it discusses |
| --- | --- |
| Leonidas Askianakis, [arXiv:2612.00887](https://arxiv.org/abs/2612.00887) | How 58 steps in the original Lean archive relate to earlier mathematical work |
| William D. Banks, [arXiv:2612.09198](https://arxiv.org/abs/2612.09198) | An exposition following the shorter rewrite, including Stepanov’s analogy and the square-root scale |
| Olga Holtz, [arXiv:2612.03144](https://arxiv.org/abs/2612.03144) | The analytic reduction, conditional on an arithmetic estimate |
| Baiying Liu, [arXiv:2611.38136](https://arxiv.org/abs/2611.38136) | A written account following Sernau’s arrangement |
| Eryk Schiller, [arXiv:2611.37492](https://arxiv.org/abs/2611.37492) | A build and dependency audit of the original archive |
| Ahmad B. Hassanat, [arXiv:2612.08225](https://arxiv.org/abs/2612.08225) | A proposal for a distributed human review |
| Jesse Thorner and Asif Zaman, [arXiv:2108.10878](https://arxiv.org/abs/2108.10878) | Background on primes in arithmetic progressions, cited in the Waterloo guide |

## Run locally

The [website](docs/index.html) uses relative paths and needs no build step. From the repository root, run the following command and open [the local page](http://localhost:8765/).

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory docs
```

[Production notes](PRODUCTION.md) cover the Python animations, typeset equations, computed plots, narration, subtitles, music and video assembly. [Voice notes](voice/VOICE.md) describe Kokoro. A Whisper transcription helped flag pronunciation issues. Technical playback tests and subtitle checks do not establish the mathematical claims.
