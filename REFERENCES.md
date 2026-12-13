# References for *Why one half?*

The film explains how Levent Alpöge and Claude’s November 20, 2026 argument applies to the Riemann zeta function. The original Lean release also covers Dirichlet L-functions. For the film’s mathematics, start with the Waterloo guide in [3](#3-the-guide-used-throughout-the-film). For the checks of the formal proof, see [4](#4-the-lean-community-statement) and [5](#5-the-verification-records-at-mit).

## 1. Alpöge’s announcement

Levent Alpöge. [Announcement of a proof of the Riemann hypothesis with Claude](https://alpo.ge/remark.pdf). November 20, 2026. Four-page announcement accompanying the Lean release.

On page 1 Alpöge asks what could play the role of multiplicity in Stepanov’s method when counting primes. He credits Claude with proposing a chain of roughly √X theta lifts for a sum of length X. The timeline on pages 3–4 traces the discovery. Items 5 and 8–10 introduce the smoothed sum, repeated lifts, and the comparison of size with divisibility.

## 2. The original Lean proof

Levent Alpöge, with Claude. [Original Lean source](https://github.com/leanprover-community/riemann-hypothesis/tree/original/src). Released November 20, 2026. The Lean community preserves the release on the `original` branch. The [repository overview](https://github.com/leanprover-community/riemann-hypothesis/blob/main/README.md) explains the branch history.

- [Statements.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Statements.lean) spells out the zero conditions. [Main.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Main.lean) presents five final theorems, including Mathlib’s `RiemannHypothesis`.
- [MainTheorems.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Supplements/Kernels/MainTheorems.lean) connects the zeta result with nonvanishing of Dirichlet L-functions to the right of the critical line, with the principal character’s pole excluded.
- [ThetaLiftLinear.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AutomorphicArithmetic/AdelicQuotients/ThetaLiftLinear.lean) gives a formal treatment of theta lifts. [GrowthBoundGivesRiemannHypothesis.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean) contains the four signed terms behind the film’s residue-class animation.
- [landauWindow.lean](https://github.com/leanprover-community/riemann-hypothesis/blob/original/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean) develops the argument using high derivatives and a bound on long intervals.

## 3. The guide used throughout the film

[*The Alpöge–Claude proof of the Riemann hypothesis explained for the Riemann zeta function*](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf). Working draft, version 2, November 22, 2026, revised December 9, 2026. 265 pages. The title page credits Claude Fable 5.2, Codex Astra 6.2, and Gemini Carbon, at the request of Michael O. Rubinstein, University of Waterloo. His [project page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) describes the scope and revision history of both guides.

| Film topic | Where to read in version 2 |
| --- | --- |
| The puzzle of 924 | [§I.2, pp. 7–8](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=7) explains the central binomial coefficient argument. The film takes n = 6. |
| Prime powers and waves | [§I.1, pp. 5–7](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=5) gives the smoothed sum, its remainder G and the Mellin transform of G. Equations (I.2)–(I.4) link the oscillations to zeta zeros. |
| Six factors of three | [§I.3, pp. 8–10](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=8) gives the seventeenth derivative of the lemniscate sine at zero in (I.8) and the divisibility estimate in (I.9). [§III.12, pp. 223–250](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=223) develops this model in detail. |
| Theta lifts and the square root | [§§I.7–I.8, pp. 18–21](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=18) explain the matrix picture. Equation (I.35) shows all four costs, including x/m and m, which balance at m = √x. |
| Recovering the full prime sum | [§§I.5–I.6, pp. 15–18](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=15) describe averaging over residue classes and controlling the three signed corrections using two auxiliary primes. |
| Can a zero hide? | [Part II, §1, pp. 30–32](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=30) proves the one-sided criterion on long intervals. Equations (II.2)–(II.3) explain the role of high derivatives and the positive part of the remainder. |

The guide takes the main inequality (M) from the formal development. [§I.12](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=27) and [§III.11](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf#page=193) identify the inputs still assumed in this exposition. The film uses the lemniscate and small integer matrices as models for mechanisms in the proof.

## 4. The Lean community statement

Lean FRO and the Mathlib Initiative. [*Lean verification of the Riemann Hypothesis*](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/). Joint statement, November 21, 2026.

The authors report that two tools compared Alpöge’s theorem with Mathlib’s statement of the Riemann hypothesis. They also report that Lean’s kernel and additional proof checkers accepted the exported proof. These are separate checks of the statement and of the derivation.

## 5. The verification records at MIT

Andrew Sutherland, MIT. [*Verification files for the Lean proof of the Riemann Hypothesis*](https://math.mit.edu/~drew/grh/). Checks run with Claude Code. Updated November 27, 2026.

Sutherland lists the five formal statements and reports the results of rebuilding the release, checking its axioms, replaying modules through Lean’s kernel and running other proof checkers. The page links to the logs. The film relies on these published reports for its account of verification.

## 6. The November 25 rewrite

Luke Sernau, with colleagues at Anthropic and Claude. [*GRH for Dirichlet L-functions, in Lean 4*](https://github.com/lsernau/grh-lean). November 25, 2026.

The repository includes readable and compact editions of a shorter proof of the same five statements. The Lean community’s [reading guide](https://github.com/leanprover-community/riemann-hypothesis/blob/main/GUIDE.md) maps its key theorems to source files. This rewrite provides context for the film companion’s comparison of the two approaches.

## 7. The Waterloo guide to the shorter proof

Michael O. Rubinstein. [*An outline of the shortened proof of the Riemann Hypothesis*](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf). University of Waterloo, first issued November 27, 2026. Version 1.5.15, December 11, 2026. 61 pages. The [project page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/#outline) credits assistance from Claude, Codex and Gemini.

Page 3 explains the change from two auxiliary primes to one. Sections 5–10 explain divisibility, volume and the square-root scale. Sections 11–14 outline the three major theorems taken from the shorter Lean proof. Appendix A gives numerical examples. The new prime filter changes the final analytic argument, so the film follows the earlier version in reference 3.

## 8. Visual inspiration

Grant Sanderson, 3Blue1Brown. [*But what is the Riemann hypothesis? Visualizing the zeta function*](https://www.3blue1brown.com/lessons/zeta/). December 9, 2016. Text adaptation by Vivek Verma. [Original video on YouTube](https://www.youtube.com/watch?v=sD0NjbwqlYw).

Sanderson’s lesson inspired the way the film relates motion in the input plane to a trace of zeta’s complex output. The film uses original animations and numerical plots. The comparison with the prime sum uses up to 80 conjugate pairs of zeros and omits the small correction from the trivial zeros.

## 9. Additional arXiv reading

The following references were collected when the repository was prepared. The papers address different versions of the argument. Their conclusions are the authors’ own, and this project has not independently verified them.

- Leonidas Askianakis, [*Recombining earlier mathematics in an AI-assisted proof: The Alpöge-Claude Lean proof of the Riemann hypothesis*](https://arxiv.org/abs/2612.00887). Sections 2, 4 and 6 discuss the November release, one-sided bounds on long intervals, and repeated lifts. The study examines 58 selected steps.
- William D. Banks, [*The Alpöge-Claude proof of the Riemann hypothesis*](https://arxiv.org/abs/2612.09198). The author follows Sernau’s rewrite. See §§2.2, 3, 9 and 10. Remark 9.1 discusses the heuristic status of the two-term balance for that rewrite. For the original film’s balance, use §I.8 of the Waterloo guide.
- Olga Holtz, [*The Riemann Hypothesis for humans*](https://arxiv.org/abs/2612.03144). This short derivation isolates the analytic argument and leaves an arithmetic estimate as an input.
- Baiying Liu, [*On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-Functions*](https://arxiv.org/abs/2611.38136). The author presents a written treatment following Sernau’s arrangement.
- Eryk Schiller, [*Does a Trivially True Predicate Invalidate a Kernel-Checked Proof? An Independent Build and Dependency Audit of the Alpöge Lean Archive for the Riemann Hypothesis*](https://arxiv.org/abs/2611.37492). Addresses a specific logical objection and reports build and dependency checks.
- Ahmad B. Hassanat, [*The Riemann Proof Atlas: organising a distributed human audit of a Lean 4 development that targets Mathlib’s Riemann hypothesis*](https://arxiv.org/abs/2612.08225). Describes the audit project and its scope.

## 10. Historical and technical background

These papers are cited in the original Waterloo guide. They give context for individual methods and do not independently validate this film.

- Paul Erdős, *Beweis eines Satzes von Tschebyschef*, Acta Litt. Sci. Szeged 5 (1932), 194–198. The binomial coefficient argument.
- Sergei A. Stepanov, *On the number of points of a hyperelliptic curve over a finite prime field*, Izv. Akad. Nauk SSSR Ser. Mat. 33 (1969), 1171–1181. The finite-field point-counting analogy.
- Enrico Bombieri, [*Counting points on curves over finite fields (d’après S. A. Stepanov)*](https://www.numdam.org/item/SB_1972-1973__15__234_0/), Séminaire Bourbaki, exposé 430 (1973). A treatment of Stepanov’s method.
- Edmund Landau, *Über einen Satz von Tschebyschef*, Mathematische Annalen 61 (1905), 527–550. The sign argument for transforms.
- Jesse Thorner and Asif Zaman, [*Refinements to the prime number theorem for arithmetic progressions*](https://arxiv.org/abs/2108.10878), Mathematische Zeitschrift 306 (2024), article 54. Distribution of primes in progressions.
