# Stage 0: are the old numbers a sound starting point?

**The numbers are real, but Stream V2 should not be the baseline.** Checked 17 December 2026 from the raw rows in [the published package](https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence/tree/3e52611a629ababac2fe5e06bbf6cbf1ad06dc86). All five figures were recomputed exactly with separate code ([recheck.py](recheck.py), [output](RECHECK.txt)). This checks the arithmetic and the design. The engine was not rerun.

| Reported figure | Recomputed | What it really shows |
|---|---|---|
| Full system v human design, +0.1500 | +0.1500 [+0.1307, +0.1693] | 4.5 more of 30 tasks. **The same 30 tasks were used for learning and for the final score,** with fresh inputs |
| Compute ratio 0.6728 | 0.6728 | Correct, with learning counted |
| Invention, +0.0967 | +0.0967 [+0.0852, +0.1082] | 2.9 of 30 tasks. Three tasks no method could solve had been singled out beforehand, with the part each one needed, and the inventor unlocked those three. **On the 10 separate transfer tasks invention added +0.0167 [-0.0129, +0.0462]: no clear gain** |
| "Cold-start transfer", +0.0778 | +0.0778 [+0.0216, +0.1340] | **Not transfer, and not Stream V2.** It comes from RSI-SO-1 and is a same-start test of the improver (below) |
| Four generations, +0.0200 | +0.0200 [-0.0248, +0.0648] | Also RSI-SO-1. Better in 7 seeds, worse in 7. No effect shown |

## What "30 untouched seeds" means
The seeds were new. The tasks were not: they are a fixed set of 30 that the designers had already studied one by one. New seeds change the inputs, not the problems, so the narrow interval says little about unfamiliar problems. On the 10 tasks kept out of learning, the full system still beat the human design by **+0.1400 [+0.1038, +0.1762]**. It was level with the earlier AI-found design (+0.0067 [-0.0192, +0.0325]) at 37% of its compute.

## Evidence against, in the same files
- The second-order system was level with a human-designed one (-0.0217 [-0.0676, +0.0242]) while using 1.97 times the compute.
- On the 10 transfer tasks it did **worse** than the frozen original with a larger task budget: -0.1100 [-0.1686, -0.0514].
- Inheritance added +0.0267 [-0.0207, +0.0740]: no clear gain.

## The most useful old result
In RSI-SO-1 the changed improver and the original improver each upgraded the **same original engine** once. The changed one's result solved 7.8 points more, with 8% fewer operations. That is the kind of test this project needs, and it is a small positive sign. Its limits: 9 practice tasks per seed, better in 7 of 20 seeds and equal in 13, upgrades picked from a list written by people, and the cost of making the changed improver left out. The study's own rule gave "partially supported", because the end-to-end gain missed its bar.

## Decision
- **Frozen starting points:** the [CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study/tree/9c325586505c6f3e0a73f303c389846ba9795660) engine for inheritance and the [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test/tree/47b0169a8cf665d26926dda14c40a78b3ccee483) original for improving the improver. Both publish everything needed to run them and make new tasks from each seed.
- Stream V2 stays as history. Its package does not include the KSR-81R engine files it imports, so it cannot run on its own.
- No old file was changed.
