# Source check of the findings that new generations start from

**Every quoted number matches its source, but the +15.77 gain is not a foundation to build on.** Checked 17 December 2026. V13 was recomputed with separate code from all 27,004 published rows ([code](recheck_v13.py), [output](RECHECK_V13.txt)). The engines were not rerun for this check.

| Quoted finding | Source says | What it means for new generations |
|---|---|---|
| V13 strings, +15.77 points over a naive flat library | +15.77, 17 seeds better and none worse | **The rival was weak.** In the same files, plain search with duplicate removal and **no learning** scored the same as the learning engine (71.3% v 71.1%) with 21% fewer operations. The naive library did 16 points worse than not having one |
| 27,004 evaluations, 20 seeds, 3 domains | Exact. Rows agree with every seed summary | The 78 handwritten tasks repeat in every seed, so seeds are not fully independent |
| Grid2D zero-shot, +12.50 over the equal-ledger baseline | +12.50 | **Not equal compute:** it used 1.91 times the operations. [A later audit](https://github.com/cainstudio/cain42-v13-fair-baseline-audit) found no reliable gain at equal total operations (-6.9 [-14.8, +1.0]) |
| No second-round compounding | -0.37, 5 seeds better, 5 worse | Confirmed, at 1.37 times the operations |
| Logic transfer below its bar | +3.75 against a bar of 5 | Confirmed. The audit's fair comparison gave +2.5, not shown |
| Transferred evaluator made no difference | 0.00 in all 20 seeds | Confirmed |
| RSI-LINEAGE-1 stage 2b: 1.000 in development, 0.125 protected | Exact; its own checker passes | The simple starting engine scored 0.625, so the search for improvements **made things worse** |
| Learning solves more but did not repay its cost | True of V13, V12, MERT-3, SCI-1 and PROOFOPT-1 | **Not true everywhere.** It repaid in [CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study), [SEQREC-1](https://github.com/cainstudio/cain42-seqrec-1-self-training) and [ONJOB-1](https://github.com/cainstudio/cain42-onjob-1-learning-study), where tasks share structure |

## Why development and protected scores came apart
In stage 2b the development tasks came from different families than the protected ones. All of the final candidates in both lineages scored 1.000 in development, so the development score could not tell good from bad. On protected tasks they scored 0.125 to 0.5. The stage 2b report calls this a fault in how the benchmark was built, not a lack of compute.

## Rules this sets for every new generation
1. **Rivals use duplicate removal** and any other standard technique the new engine uses.
2. **Operations are matched in total,** learning included, not only as a limit per task.
3. **No choosing on a saturated score.** If most candidates are near 100% in development, harder development tasks are needed first.
4. **Development holds out whole families,** so a candidate is chosen for how it does on families it was not tuned on. Protected families stay separate from both.
5. **The parent is always in the final test.** A child that scores below its parent is reported as a regression and does not become a parent.
