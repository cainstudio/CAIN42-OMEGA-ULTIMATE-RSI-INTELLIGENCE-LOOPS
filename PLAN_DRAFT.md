# Staged plan (draft, not frozen)

Nothing below has run as part of this plan. Each stage gets its own frozen plan, published before its final runs.

| Stage | Question | Arms from the 13-arm design | Goes ahead when |
|---|---|---|---|
| 0 | Are the old numbers a sound baseline? | 0 | **Done** |
| 1 | Does an improver that improved itself beat the original from the same start? | 0, 4, 12 | **Running:** [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test) |
| 2 | Does the answer hold for a different kind of improver, written as small programs? | 0, 4, 12 | Stage 1 is scored, and a known better improver is detectable in development |
| 3 | Does each loop help **by itself** on the same outside tasks? | 0, 1, 2, 3, 5 | The common core's own plan and results are public |
| 4 | Do the loops that helped work better **together**? | 6, 7, 8 | At least two loops passed alone |
| 5 | Which part of the full system matters? | 9, 10, 11 | The full system beat its best single part |

**Why not all 13 arms at once?** Combining parts that do not help alone mostly adds cost, and this project has one shared two-core server. Skipped arms will be reported as not run.

## Rules for every stage
1. Every editor gets the same original target, the same budget and the same fresh tasks.
2. All compute counts, including the cost of making an improver. Processor time is reported for each arm.
3. Tasks, not only seeds, must be new in the final test. Stage 0 shows why.
4. One primary comparison, a pass mark and a stopping rule are fixed in advance. No adding seeds until a result looks good.
5. Controls always include the original given all the compute, and random search.
6. A separately written scorer must agree.
7. Capability, transfer, cost and regressions are reported separately, never as one score.
8. No candidate replaces a baseline or reaches a production system by its own evaluation. People approve that.

## Known risk
In development, carrying learned step prices and a small library between outside tasks gave no gain, and memory from other domains made results worse. Stage 3 may well find that inheritance does not help there.
