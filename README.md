# CAIN-42 Omega: five loops of self-improvement research

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED

**Can CAIN-42 get better at finding, checking and passing on its own improvements?** This repository joins the studies that test it, one loop at a time.

**Status, 17 December 2026: Stage 0 is done. No five-loop system has been built or tested yet.**

## The five loops
| Loop | Question | Best evidence so far | State |
|---|---|---|---|
| A. Capability | Does it solve more, on tasks it has not seen? | [7 of 20 general abilities shown, all narrow](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/evolution/capabilities/README.md) | Common core in development |
| B. Discovery | Do its ideas turn out to be useful? | Choosing experiments helped, but practice did not repay its cost ([SCI-1](https://github.com/cainstudio/cain42-sci-1-physics-law-study)) | Inputs collected, no new test |
| C. Self-improvement | Do its own changes help at equal compute? | Yes where tasks share structure ([CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study)) | Supported in narrow worlds |
| **D. Improving the improver** | Does a changed improver improve the same target better? | A small positive sign in an older study ([Stage 0](stage0/BASELINE_CHECK.md)) | **[IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test) final runs under way** |
| E. Inheritance | Do finds survive and help later generations? | +12.9 points while the world stays the same, gone by generation 5 when it drifts ([CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study)) | Supported in unchanging worlds |

## Read next
- [Stage 0: check of the old headline numbers](stage0/BASELINE_CHECK.md)
- [Source check of V13, stage 2b and the learning-cost finding](stage0/FRONTIER_CHECK.md), with five rules for new generations
- [Staged plan, draft](PLAN_DRAFT.md): which arms run, in what order, and what stops them
- [Levels](LEVELS.md): how the project's levels 0 to 5 map to the published ladder

## Check Stage 0 yourself
```
git clone https://github.com/cainstudio/cain42-hda1-stream-v2-rsi-evidence old && git -C old checkout 3e52611
python3 stage0/recheck.py old/CAIN42_HDA1_RSI_MISSION_2026-12-11 | diff - stage0/RECHECK.txt && echo SAME
```

## Who did this
AI agents (Claude, by Anthropic) wrote the engines, plans, tests and this check, directed by the owner of FIRME AI CORPORATION. Everything here is internal work, not outside replication.
