# Winning chances lost per move: recent form and rating tiers

2026-12-18. Asked for by Justin after a 1520 rating high. **Status:
exploratory, except the one comparison marked below.** Scripts:
`chess/scripts/wploss/` (`tiers.py`, `compare.py`, `demand.py`, `punish.py`, `matched.py`,
`clock.py`, `common.py`).

**Metric.** Drop in Lichess win probability on a move, clipped at 0, averaged
over all own moves, from the stored depth-12 evals. "3.9" means 3.9 points of
win chance per move. "Big error" = a drop of 15+ points, move 13 on.

## 1. The 1520 (2026-12-18)

New high (previous: 1513 intraday in Aug 2026). 1418 on Dec 15, then about 29
wins in 40 games. Move quality in the 38 games since Dec 16 CT was no better
than in the 108 before them (3.39 vs 3.34); opponents erred more and more +3
positions were won (87% vs 63%). Read the jump as mostly luck.

Post-block games (146) against 2026 before the block, metric fixed before
annotating: 3.35 vs 3.88, p = 0.001; selection-aware test (hottest 146-game
window in each shuffle, 3+2 pool) p = 0.004. Lowest of any 146-game window in
the ~5,800 earlier Lichess games. Hanging-material rate 3.08% vs 3.57%,
p = 0.61: no evidence about F.

## 2. Since Nov 7 against the plateau (exploratory)

Plateau = 2025-04-01 to 2026-09-02 UTC, 3,885 games. Justin chose Nov 7 after
seeing results.

| | plateau | since Nov 7 (340) | p |
|---|---|---|---|
| own loss per move | 3.91 | 3.49 | < 0.0001 |
| own big errors | 7.65% | 6.36% | 0.0015 |
| opponents' loss | 3.85 | 3.51 | 0.0005 |
| own minus opponents | +0.06 | -0.02 | 0.28 |
| same, adjusted for opponent rating | +0.09 | -0.06 | 0.045 |

- Sep 3 - Nov 6 was flat against the plateau (3.84, p = 0.33; adjusted gap
  p = 0.76).
- Engine check: 60 F-block games re-annotated gave 3.99 vs 3.95 stored.
- Holds when standardized on phase x eval cells.
- **Do not use the raw own-minus-opponents gap as a progress measure.**
  Matchmaking keeps opponents at his rating, so it sits near zero even if he
  improves. Adjust for opponent rating with the panel slope (0.13 per 100
  points). The slope is treated as known, so p = 0.045 is slightly generous.
- The adjusted change, -0.14, is about 100 points on the panel slope, with a
  rough 95% range from 0 to 210. The raw change (-0.42) would read as 300
  points, which is not believable as skill alone.

## 3. Were the games "calmer"? Not by this measure

Both sides' errors fell, so one guess was easier positions. `demand.py`: 1,100
positions per group (one per game, moves 5-40, eval within +/-3), every legal
move scored at depth 8.

| | plateau | since Nov 7 | panel 1300-1499 |
|---|---|---|---|
| best move ahead of second best (pts) | 4.7 | 4.9 | 4.8 |
| moves within 5 pts of best | 6.2 | 6.5 | 5.3 |
| share of legal moves losing 15+ | 54% | 54% | 55% |
| queens still on | 84% | 83% | 87% |
| player's loss on these moves | 5.4 | 4.3 | 5.5 |

The positions were about equally demanding and he lost less in them. Intervals
are about +/-10% on the first row, so a small difference is not excluded, and
depth 8 does not measure how hard a move is for a human to see. Why opponents'
errors also fell is **unexplained**. His positions offer slightly more
acceptable moves than the panel's, which may be part of why he and his
opponents both read low for their rating.

## 4. Rating tiers (panel, players within 100 points)

| rating | loss per move | big errors | player-games |
|---|---|---|---|
| 1100s | 4.46 | 8.6% | 2,676 |
| 1200s | 4.46 | 8.5% | 14,566 |
| 1300s | 4.29 | 8.2% | 16,783 |
| 1400s | 4.19 | 8.0% | 16,459 |
| 1500s | 4.04 | 7.7% | 12,209 |
| 1600s | 3.97 | 7.7% | 8,080 |
| 1700s | 3.75 | 7.0% | 3,780 |
| 1800s | 3.59 | 6.7% | 1,155 |
| 1900s | 3.19 | 5.3% | 497 |

Slope -0.13 per 100 points. 3+2 alone reads about 0.1 lower in most tiers.
Single players in the 1400s range from 3.2 to 5.1 over a month, and Justin's
own opponents read lower than panel players of the same rating (1300s: 3.90 vs
4.29). **So this cannot be converted into a rating.** Use it for within-player
change.

## 5. Test for the next games, fixed 2026-12-18 before any were played

New games = rated Lichess 3+2/5+0 after 2026-12-18 16:02:20 UTC. Baseline =
the plateau above. Each test is run once; no looks in between.

1. **First 300 games: own loss per move.** `compare.py`, one-sided (lower),
   p < 0.05. Detects about 0.27 at 80% power; the change to replicate is 0.42.
   Pass = the lower-error play is persisting.
2. **First 600 games: adjusted gap.** One-sided, p < 0.05, slope fixed at
   0.132. Detects about 0.14 at 80% power, the size seen here. At 300 games it
   would miss an effect this size about 4 times in 10, hence the wait.
   Pass = he has improved relative to opponents' strength.

`compare.py` prints two-sided p; halve it when the difference is negative.
Rating decides nothing.

Sections 6-8 were added later the same day and change nothing in this test.

## 6. Missed chances against other errors (`punish.py`, Justin's idea)

A "chance" is a move right after the other side dropped 15+ points. Idea: if
he errs less, opponents have fewer chances to miss, so their loss falls too.

| | own plateau | own recent | opp plateau | opp recent |
|---|---|---|---|---|
| chances, % of moves | 6.09 | 5.23 | 6.26 | 5.22 |
| loss on a chance | 10.65 | 9.66 | 10.51 | 9.72 |
| loss on other moves | 3.47 | 3.15 | 3.41 | 3.17 |
| punished (gave back < 5) | 59.1% | 59.5% | 59.7% | 61.0% |

- Real, but about a fifth of the opponents' fall: -0.07 of -0.34. Same at 10-
  and 20-point cut-offs.
- Own gain is mostly on other moves (-0.30 of -0.42). Punish rate unchanged.
- Missed chances are about 17% of own loss in the plateau.
- Panel: chances fall from 7.3% of moves (1200s) to 4.4% (1900s); punish rate
  rises from 54% to 62%. Justin's 59% compares with 55-56% at 1300-1499.
- Only the immediate reply counts; a chance left on the board is not tracked.

## 7. Opponent rating and deflation (`matched.py`)

- **Matching on rating (50-point bins) and time control:** opponents' loss
  3.51 vs 3.75 (p = 0.013), against 3.85 unmatched. Rating covers about 0.10
  of the 0.34. Adding colour/opening family changes nothing (3.76). Own loss,
  same matching: 3.49 vs 3.91 (p < 0.001).
- **No rating deflation seen.** Unselected panel opponents at the same rating
  and time control: 4.176 in Sep 2025, 4.176 in Sep 2026, difference 0.00
  [-0.04, +0.04], so a shift over about 30 rating points in that year would
  have shown. His own opponents at matched rating show no downward trend
  through the plateau; the fall starts in November.
- Left over after rating (0.10) and fewer chances (0.07, overlapping a
  little): roughly 0.17-0.24, unexplained. Luck of the draw is live at this p.

## 8. Clock (`clock.py`, 3+2 only, found while looking, not predicted)

Seconds left at move 25 (games that got there):

| | own | opponents |
|---|---|---|
| Apr - Jun 2025 | 83 | 94 |
| Jul - Dec 2025 | 70 | 93 |
| Jan - Sep 2 2026 | 74 | 91 |
| Sep 3 - Nov 6 | 74 | 94 |
| Nov 7 - 24 | 97 | 95 |
| since Nov 25 | 86 | 92 |

- Recent 91.5 vs plateau 77.9, p < 0.001. His long-standing deficit is nearly
  gone. Post-hoc, with a window picked after the fact: a flag, not a finding.
- It is not *how* loss fell: holding clock level fixed, the change in clock mix
  explains 0.00 of the 0.44; he loses less at every clock level. So he played
  faster without paying for it.
