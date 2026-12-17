# Staged plan (draft, not frozen)

Nothing below has run as part of this plan. Each stage gets its own frozen plan, published before its final runs.

| Stage | Question | Arms from the 13-arm design | Goes ahead when |
|---|---|---|---|
| 0 | Are the old numbers a sound baseline? | 0 | **Done** |
| 1 | Does an improver that improved itself beat the original from the same start? | 0, 4, 12 | **Running:** [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test) |
| 2 | Does the answer hold for a different kind of improver, written as small programs? | 0, 4, 12 | Stage 1 is scored, and a known better improver is detectable in development |
| 3 | Does each loop help **by itself** on the same outside tasks? | 0, 1, 2, 3, 5 | The common core's own plan and results are public |
| 4 | Do the loops that helped work better **together**? | 6, 7, 8 | At least two loops passed alone, or a pair passed the pairing pilot below |
| 5 | Which part of the full system matters? | 9, 10, 11 | The full system beat its best single part |

**Why not all 13 arms at once?** Combining parts that do not help alone mostly adds cost, and this project has one shared two-core server. Skipped arms will be reported as not run.

## Stage 3 tasks, chosen 17 December 2026
Chosen before any result of the common core's own final run existed, because that run will use up its unseen tasks.

| Set | Size | What it tests |
|---|---:|---|
| **Main:** ARC-AGI-2 public training tasks that share no name and no example with ARC-AGI-1 | 233 | Problems new to the core |
| **Second, reported apart:** 1D-ARC items the core has not used | Counted at freezing (901 items in total, 18 types) | New items of known types, so not unfamiliar problems |

- The main set is split in two by a hash of the task name: half for checking difficulty, half kept for the final test.
- **Difficulty check first.** Only plain search runs on the first half. If it solves under 5%, the set is too hard to show a difference, and another set is chosen before any loop is run on it.
- ARC-AGI-2 evaluation tasks are not used: an earlier CAIN engine solved 0 of 120, so they could not separate the loops.
- These tasks are public. An earlier CAIN engine has run on them, and the AI agents writing the code may have seen them. They are new to the core, not secret.
- One pass mark for all four loops, with correction for four tests. Results are averaged by task family where families exist, because tasks of one type are not independent.

## Pairing pilot
Some loops cannot show their value alone: discovery finds nothing lasting if nothing is kept. So two pairs get one cheap pilot on development tasks: discovery with inheritance, and self-improvement with improving the improver. Pilot results are exploratory. They can open Stage 4 but never count as evidence for a claim.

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
