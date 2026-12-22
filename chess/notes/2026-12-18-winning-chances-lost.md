# Winning chances lost per move: recent form and rating tiers

2026-12-18. Asked for by Justin after a 1520 rating high. **Status:
exploratory, except the one comparison marked below.** Scripts:
`chess/scripts/wploss/` (`tiers.py`, `compare.py`, `demand.py`, `punish.py`, `matched.py`,
`clock.py`, `clockpanel.py`, `pace.py`, `oppclock.py`, `otherclock.py`,
`behaviour.py`, `behaviour2.py`, `changepoint.py`, `changepoint2.py`,
`changepoint3.py`, `caro.py`, `common.py`).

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

## 5. Removed: tests on future games

This section set two tests on future games, at 300 and 600. Justin had not
approved them, and he has said he wants no new formal tests. **Withdrawn
2026-12-22.** Games after 2026-12-18 16:02:20 UTC carry no restriction and can
be analysed at any time.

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
- Unadjusted, the change in clock mix explains 0.00 of the 0.44 fall in own
  loss. **Superseded by section 10:** with move number held fixed, own clock
  covers about 0.11.

## 9. Clock and error rate (`clockpanel.py`, `pace.py`)

Moves 13+, eval within 3 pawns, regression with move-number, eval, rating and
just-given-a-chance terms, 95% game-clustered intervals. Panel: 772,924 moves.
Extra loss per move against 2+ minutes left, opponent's clock held fixed:

| own clock | panel 3+2 | panel 5+0 | Justin, plateau 3+2 |
|---|---|---|---|
| 60-119s | +0.13 +/- 0.10 | +0.42 +/- 0.11 | +0.45 +/- 0.33 |
| 30-59s | +0.19 +/- 0.17 | +0.85 +/- 0.19 | +0.86 +/- 0.54 |
| 20-29s | +0.56 +/- 0.25 | +1.13 +/- 0.31 | +1.52 +/- 0.82 |
| 10-19s | +1.15 +/- 0.25 | +1.10 +/- 0.33 | +2.19 +/- 0.78 |
| < 10s | +1.22 +/- 0.30 | +1.89 +/- 0.43 | +3.29 +/- 1.06 |

- Increment: 5+0 carries an extra +0.76 / +0.01 / +0.63 / +0.74 / +0.36 over
  3+2 at < 10 / 10-19 / 20-29 / 30-59 / 60-119s, beyond the +0.34 gap at
  120s+. Useful when short of time; the 10-19s cell does not fit.
- Lead over the opponent, own clock fixed: within about 0.4 at any lead. But
  from a level eval at move 25 the 3+2 panel score runs 29% (60+ behind), 38,
  43, 46, 52, 56, 65% (60+ ahead). Not causal: better players are also faster.
- Pace as a trait (player-months, rating held): +10s left at move 25 goes with
  +0.05 +/- 0.04 loss on moves 13+ in 3+2 and 0.00 +/- 0.03 in 5+0.

His own pace, 3+2, local dates:

| | games | clock at 25 | 10s+ thinks by 25 | loss | moves at <= 20s |
|---|---|---|---|---|---|
| plateau | 2,924 | 78 | 5.0 | 3.93 | 10.3% |
| Sep 3 - Nov 4 | 513 | 74 | 5.2 | 3.80 | 10.9% |
| Nov 5 - 15 | 74 | 93 | 4.3 | 3.65 | 2.7% |
| Nov 16 - 24 | 130 | 100 | 3.8 | 3.65 | 4.0% |
| Nov 25 - Dec 18 | 146 | 84 | 4.7 | 3.35 | 9.6% |

The pace advice (cap thinks near 10s, 2:00 at move 20) was given on Nov 16,
after the speed-up had begun. Period cuts are post hoc.

## 10. Does clock use explain the fall on either side? (`oppclock.py`)

**The opponents' half of this is withdrawn; see section 11.**

3+2, all moves, recent minus plateau as controls are added:

| controls | opponents' loss | own loss |
|---|---|---|
| move number | -0.35 +/- 0.17 | -0.47 +/- 0.18 |
| + opponent rating | -0.27 | -0.46 |
| + mover's clock | -0.27 | -0.35 |
| + other side's clock | -0.20 | -0.37 |
| + other side's last think | -0.19 +/- 0.17 | -0.37 +/- 0.18 |
| + just given a chance (section 6) | -0.14 +/- 0.15 | -0.33 +/- 0.16 |

- **Opponents: about 0.07-0.08 of 0.35, through his clock, not theirs.** They
  lose less when he has more time left, and he had more.
- **Own: about 0.1 of 0.47.**
- Against a causal reading: opponents were at 3.66 in the fast spell (Nov 5-24,
  180 games) and 3.37 after he slowed again (170 games). Low clocks also mark
  hard games. Treat 0.07 as a ceiling-ish estimate.
- With everything in, the opponents' leftover is within noise of zero; his own
  is not. The controls overlap and are partly caused by his own play, so this
  is bookkeeping, not proof.

## 11. Do players err less when the other side has more time? (`otherclock.py`)

Asked by Justin, who doubted section 10. Panel, 39,252 games, his not included.

- **The correlation is there.** 3+2, own clock held, extra loss against the
  other side having 2+ minutes: +0.91 / +0.58 / +0.48 / +0.36 / +0.29 at < 10 /
  10-19 / 20-29 / 30-59 / 60-119s. 5+0 is similar.
- **More than half is messy games.** Adding recent mistakes by both sides and
  pieces traded: +0.36 / +0.25 / +0.24 / +0.15 / +0.14.
- **Habit test: nothing.** A panel player's usual clock at move 25, measured in
  his *other* games, against the loss of the opponents he meets, per +10s:
  3+2 +0.012 +/- 0.025 (28 players), 5+0 -0.026 +/- 0.025 (62 players),
  player-clustered. Crediting Justin's +14s with the 0.08 in section 10 needs
  about -0.05, which the 3+2 result excludes.
- Movers do not speed up when the other side is under 10s.

**So his clock explains little or none of the opponents' fall.** Rating plus
fewer chances leave -0.19 +/- 0.15 of their 0.35 unexplained. His own fall
with the same two controls and no clock term: -0.41 +/- 0.16.

## 12. What is he doing differently? (`behaviour.py`, `behaviour2.py`)

3+2. Plateau 2,897 games, recent 336 (191 to Nov 24, 145 after). 57 rows
scanned, so * marks rows passing Benjamini-Hochberg at 5%. The two recent
spells are shown apart: a real change should show in both.

| | plateau | Nov 7-24 | Nov 25 on | opponents, plateau -> recent |
|---|---|---|---|---|
| loss, moves 1-12 * | 3.03 | 2.76 | 2.62 | 3.33 -> 3.24 |
| loss, moves 13-25 | 5.08 | 4.97 | 4.48 | 4.78 -> 4.26 |
| loss, moves 26+ * | 3.78 | 3.26 | 3.04 | 3.49 -> 3.11 |
| big errors, judgement, per 100 moves * | 3.13 | 2.75 | 2.52 | 2.90 -> 2.71 |
| big errors, left free material * | 0.33 | 0.19 | 0.14 | 0.34 -> 0.20 |
| big errors, ignored a standing threat | 0.85 | 0.73 | 0.70 | 0.82 -> 0.67 |
| big errors, move itself hung something | 0.67 | 0.59 | 0.48 | 0.66 -> 0.64 |
| loss on moves of 0-2s * | 2.66 | 2.35 | 2.11 | 2.81 -> 2.55 |
| share of moves of 0-2s | 41.2% | 42.8% | 39.7% | 43.2 -> 43.8% |
| share of moves of 10s+ * | 16.6% | 13.6% | 16.2% | 14.0 -> 14.0% |
| loss when +3 or better * | 4.53 | 3.54 | 3.34 | 4.01 -> 3.66 |
| seconds a move when +3 or better | 5.6 | 4.9 | 5.3 | 4.8 -> 4.7 |
| score after reaching +3 | 67.3% | 74.8% | 73.2% | |
| queens off by move 25 * | 32.7% | 37.2% | 44.1% | |
| games in sessions of 5+ * | 49.2% | 47.1% | 23.5% | |

"Judgement" = a 15+ point drop that does not allow mate, hang material, leave
material, or follow an opponent's big error. Mechanical, depth 12.

Read:

1. **Better ordinary decisions.** Judgement errors are the largest single
   fall (about 0.5 per 100 moves) and the opponents' barely moved. It is in
   the opening, after move 25, at level, and at +3 or better.
2. **Quick moves are better, not rarer.** Same share of 0-2s moves, about 16%
   less lost on them.
3. **Winning positions are handled better:** less lost, a little faster,
   better score (score p = 0.046, not *). This is the item closest to advice
   given on Nov 16 and to the trades study of Nov 25-26.
4. **More queen trades**, with either side taking first about equally. Having
   queens off covers about 0.05 of his 0.44 and 0.04 of the opponents' 0.34.
   Minor.
5. **Sessions are shorter since Nov 25**, but loss did not rise with game
   number in a session in the plateau (3.98 first game, 3.86 from the 7th),
   so this is not a likely cause.
6. **No clear change in hanging things.** Both hang rows fall, neither
   reliably. Opening mix is unchanged.

**What has not changed:** at +1 to +3, judgement errors are 6.80 -> 6.78 per
100 moves (opponents 6.20 -> 4.80). More than double his rate in any other eval band.
That is the clearest next target.

Timing: the improvement predates the chess-study site, the review habit and
the pace advice, all of which start Nov 16-26, though it is larger after them.
Nothing here separates practice effects from each other or from luck.

## 13. When did his time use change? (2026-12-21, `changepoint*.py`)

3+2, F block (Sep 3 - Nov 24, 676 games), one change point per measure. p from
shuffling whole days with the search over dates included; 80% interval from a
day bootstrap.

| measure | first day after | 80% interval | before -> after | p |
|---|---|---|---|---|
| clock at move 25 | Nov 5 | Oct 29 - Nov 14 | 74 -> 98 | 0.0003 |
| s/move, moves 2-12 | Nov 5 | Oct 29 - Nov 13 | 4.4 -> 3.6 | 0.0007 |
| s/move, moves 13-25 | Nov 3 | Nov 3 - Nov 16 | 8.1 -> 7.0 | 0.0003 |
| 10s+ thinks by move 25 | Oct 28 | Oct 28 - Nov 14 | 5.3 -> 4.2 | 0.0007 |

Opponents' pace: no change (p = 0.52, 0.79). Dropping the 53-game rush of
Nov 24 leaves clock at 25 on Nov 5 (p = 0.0005); opening pace moves to Oct 29.

| 3+2 | games | s/move 2-12 | clock at 25 |
|---|---|---|---|
| Sep 3 - Oct 28 | 399 | 4.5 | 73 |
| Oct 29 | 22 | 3.5 | 94 |
| Oct 30 - Nov 4 | 62 | 4.3 | 71 |
| Nov 5 - 15 | 71 | 3.7 | 93 |
| Nov 16 - 18 | 27 | 3.5 | 115 |
| Nov 19 - 23 | 42 | 3.7 | 90 |
| Nov 24 | 53 | 3.5 | 102 |
| Nov 25 - Dec 10 | 63 | 4.2 | 78 |
| Dec 11 - 18 | 76 | 4.2 | 88 |

- **Pace and accuracy do not line up.** Loss per move has no change point in the
  block (p = 0.94). Over Sep 3 - Dec 18 it lands on Dec 4, 3.83 -> 3.34 (per-game
  means), p = 0.03: weak, date uncertain.
- **He has been this fast before.** May - Aug 2026: 89s at move 25, loss 4.01
  [3.73, 4.27] (197 games); Jan - Apr: 69s, 3.92 [3.78, 4.06] (573).
- **10+0 games:** none from Sep 29 to Nov 25; 30 from Nov 26 to Dec 13, 28 of
  them by Dec 2. So they did not start the speed-up. They sit just before the
  weak Dec 4 date, but the review habit and study pages began the same week.
  About 12s a move on moves 13-25 there against 7-8 in 3+2. Not annotated, not
  stored; export from Lichess with `perfType=rapid`.
- Cause of the speed-up unknown. The Nov 16 pace advice came after it.
- Covers games up to 2026-12-18 16:02:20 UTC only.

## 14. Did the Caro cards help Caro games? (2026-12-21, `caro.py`)

Cards live 2026-11-26. 3+2, own loss per move, plateau -> since:

| | plateau | since Nov 26 | games since |
|---|---|---|---|
| Caro | 3.78 | 3.29 | 45 |
| other Black | 4.29 | 3.67 | 26 |
| White | 3.90 | 3.29 | 75 |

Extra change in Caro games over the rest: +0.13 +/- 0.65 (p = 0.69); moves
1-12 +0.51 +/- 0.69; moves 13-25 -0.34 +/- 1.17. **No sign of a Caro-specific
gain, but 45 games would miss anything under about 0.9.** Useful half: the
improvement is spread across openings, so Caro knowledge is not its main
source. Next look: moves 13-25, after a few months of games.

## 15. Have recent opponents been worse? (2026-12-22, exploratory)

Justin's impression of the last two weeks. Through 2026-12-22 17:20 UTC, all
3+2, `compare.py 2026.12.08 2026.12.31`:

| | plateau (3,885) | since Dec 8 (146) | p |
|---|---|---|---|
| opponents' rating | 1376 | 1472 | |
| opponents' loss per move | 3.85 | 3.27 | 0.0002 |
| own loss per move | 3.91 | 3.21 | < 0.0001 |
| gap, adjusted for opponent rating | +0.09 | -0.15 | 0.024 |

Score 80-5-61 (56.5%) against 49.3% expected from ratings.

| | games | opp. rating | opp. loss | W-D-L |
|---|---|---|---|---|
| Dec 8 - 15 | 79 | 1450 | 3.12 | 37-3-39 |
| Dec 16 - 18, 16:02 UTC | 38 | 1468 | 3.76 | 27-1-10 |
| Dec 18, 18:44 UTC - Dec 22 | 29 | 1539 | 3.06 | 16-1-12 |

**No: they have erred less than usual**, also after adjusting for rating (3.36
vs 3.82). Only the middle spell was near the plateau level. Window chosen by
Justin after playing the games, so the p-values are generous; the last row is
29 games and noisy.
