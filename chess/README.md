# chess

Canonical game corpus and analysis tooling for Lichess account `jamorgan`.

This folder is **not a published site** — unlike the other top-level folders in
this repo, there's no `index.html` here. It lives in the repo so the corpus and
scripts are findable and updatable from any session. (Pages does still serve the
files at `https://justinmorg.github.io/chess/...` since it publishes the whole
repo root; nothing here is secret, but nothing here is meant to be browsed
either.)

## Explaining results — read this before writing any of them up

**This README is dense on purpose. Conversation must not be.**

The file is written for a future session picking this up cold, so it is packed
with caveats, scope lines and p-values, and that density is doing real work
here. It does the opposite of real work when the same register gets used to
explain a result to Justin, who has said plainly that these explanations are
often hard to follow. **Two registers. Keep them separate.** If an explanation
reads like this file, it is wrong for the conversation.

Rules for explaining any result:

1. **Lead with the answer in one plain sentence, before any number.** "Leaving
   the opening book early does not make your positions worse" — not "O1 returns
   rho = −0.056 at p = 0.14."
2. **Say what it means for how he plays or studies.** Every result ends with
   "so what". Often the honest answer is "this changes nothing you do," and
   that is a fine answer — but say it, don't leave it to be inferred.
3. **Translate every number into something physical.** 80cp is "about
   four-fifths of a pawn." 200cp is "a rook for a knight, roughly." A p-value
   is "how likely this is to be a coincidence." A rank correlation near zero is
   "the two things don't track each other."
4. **Define the jargon in the conversation, every time, not just here.** cp,
   rho, permutation test, standardization, held-out, stratified, floored,
   eligible move. Familiarity with the README is not familiarity with these
   terms, and re-defining them costs one clause.
5. **Say what the test could and could not have caught, in plain units.** "If
   it cost most of a pawn I'd have seen it; if it costs a tenth of a pawn I
   couldn't tell." A null with no resolution attached is not an answer, and a
   resolution stated only in centipawns is not an explanation.
6. **Explain why a control was needed, not just that it was applied.** "Which
   opening you face isn't your choice, and some are easier — so I only compared
   games within the same opening." One sentence, and the whole design becomes
   legible.
7. **If he would have to ask "so what did you find?", the write-up is not
   finished.** That question is the failure signal. Do not answer it by
   restating the table more slowly; rewrite the explanation from the answer
   outward.

The caveats still travel — this project's whole asset is that its numbers
survive re-testing, and hiding a limitation to make an explanation cleaner
would be worse than any amount of density. The requirement is to state
limitations in plain words, not to drop them.

## Layout

```
chess/
├── data/
│   ├── jamorgan_blitz_2026_analyzed.pgn.gz   canonical corpus (gzipped)
│   ├── jamorgan_blitz_2025_raw.pgn.gz        2025 games, clocks only, NO evals
│   ├── jamorgan_blitz_2023_2024_raw.pgn.gz   2023-24 games, clocks only, NO evals
│   ├── jamorgan_blitz_2024h2_analyzed.pgn.gz Aug-Dec 2024 slice, depth-12
│   ├── jamorgan_blitz_2025q1_analyzed.pgn.gz Q1 2025 slice, depth-12 annotated
│   ├── jamorgan_blitz_2025q2_analyzed.pgn.gz Q2 2025 slice, depth-12 annotated
│   ├── jamorgan_blitz_2025q3_analyzed.pgn.gz Q3 2025 slice, depth-12 annotated
│   ├── jamorgan_blitz_2025q4_analyzed.pgn.gz Q4 2025 slice, depth-12 annotated
│   ├── jamorgan_blitz_2023_analyzed.pgn.gz   2023 Lichess, depth-12 annotated
│   ├── jamorgan_blitz_2024rest_analyzed.pgn.gz
│   │                                      2024 Lichess not in the H2 block
│   ├── chesscom_justinmorg_blitz_raw.pgn.gz  all chess.com blitz, unannotated
│   ├── chesscom_justinmorg_2024q4_analyzed.pgn.gz
│   │                                      chess.com Sep-Dec 2024, depth-12
│   ├── chesscom_justinmorg_2026febapr_analyzed.pgn.gz
│   │                                      chess.com Feb-Apr 2026, depth-12
│   ├── chesscom_justinmorg_2023_analyzed.pgn.gz
│   │                                      chess.com Jun-Nov 2023, depth-12
│   └── chesscom_justinmorg_2024janapr_analyzed.pgn.gz
│                                          chess.com Jan-Apr 2024, depth-12
└── scripts/
    ├── annotate.py                           add depth-12 [%eval] to a PGN
    ├── chesscom_filter.py                    raw chess.com export -> blitz PGN
    ├── blockstats.py                         permutation tests across blocks
    ├── annot_inc.py                          resumable annotate — use for big jobs
    ├── longitudinal.py                       compare annotated blocks over time
    ├── outcomes.py                           score from non-winning games; flag wins
    ├── phases.py                              phase map — where losses come from
    ├── material.py                           outcome vs material on board (24..0)
    ├── clockstate.py                         clock state per outcome bucket
    ├── merge.py                              fold new games into the corpus
    ├── hanging.py                            find winning positions where material hung
    ├── features.py                            per-own-move feature tables for all blocks
    ├── multipv.py                             resumable multi-PV — adequate-move counts
    ├── oppmove.py                             opponent's previous move vs my blunder rate
    ├── firstdrop.py                           first major deterioration per game (thread 2)
    ├── forcingtest.py                         missed forcing move, or move that loses to one?
    ├── coincide.py                             do the standing-threat and first-drop findings overlap?
    ├── thread7.py                              does error severity skew fast? (pre-specified; fails)
    ├── clockdecomp.py                          clock effect vs difficulty effect
    ├── ratingexcursion.py                     was a rating peak real, or a random walk?
    ├── pawnpiece.py                            are pawn moves more dangerous than piece moves?
    ├── pawnpiece_prespec.md                    pre-spec for the above (pre-specified; null)
    ├── eglevel.py                              block homogeneity of the level-endgame score
    ├── eglevel_prespec.md                      pre-spec for the above (pre-specified; null)
    ├── q4hang_prespec.md                       Q4 2025 as a held-out hanging-material replication block
    ├── quiet43.py                              characterizing the 43% H2 doesn't cover
    ├── depthlabel.py                           at what search depth does a blunder become visible?
    ├── depthlabel_analyze.py                   detection depth vs think time (pre-specified; v1 gate failed, v2 null)
    ├── depthlabel_prespec.md                   pre-spec v1
    ├── depthlabel_prespec_v2.md                pre-spec v2 (100cp shallow cutoff, written after v1 gate failed)
    ├── pvplayout.py                            delayed tactic or positional decay?
    ├── openings.py                             recover the played book from move times
    ├── build_drills2.py                      rebuild the /chess-drills P set
    ├── build_reflect.py                      rebuild the /chess-drills R (reflection) set
    ├── build_forward.py                      rebuild the /chess-drills F (play-forward) set
    ├── verify_labels.py                      depth-18 re-eval of every F SEE>=150 step
    ├── gap.py                                scope measurement: what the SEE rule misses
    ├── fbackup.py                            archive a group F export (refuses if history shrank)
    ├── scanlevel.py                          which scan level (sight / value / count) catches each hang
    ├── matedanger.py                         mate-danger flags per position (bucket M2)
    ├── buckets.py                            error rate by position bucket over time (pre-specified)
    ├── buckets_prespec.md                    pre-spec for the above
    ├── vsopp.py                              opponents' bucket rates as a same-rating benchmark
    ├── mgcolour.py                           MG error rate by colour / family vs opponents (exploratory)
    ├── englundpanel.py                       Englund edge by 1.d4 player's rating, panel (exploratory)
    ├── wploss/                               winning chances lost per move: tiers, date ranges, position demand
    ├── panelrep.py                           panel players using his openings, within-player alternatives
    ├── payoff_stakes.py                      per-bucket errors/game and realized cost per error
    ├── payoff_model.py                       stakes x standing x panel improvability (exploratory)
    ├── resignflag.py                         resignations and flags as errors vs opponents and panel (exploratory)
    ├── build_drills.py                       superseded — see below, do not run
    └── test_see.py                            sanity checks for the SEE routine
```

## The corpus

`jamorgan_blitz_2026_analyzed.pgn.gz` is every rated blitz game played by
`jamorgan` in 2026 to date. Verified contents as committed:

| | |
|---|---|
| Games | 1,515 |
| Date range | 2026-01-02 21:52:38 → 2026-08-19 18:48:59 UTC |
| Plies | 98,791 |
| Event type | `rated blitz game` (all 1,515) |
| Results | 721 W / 749 L / 45 D (from the raw `Result` tag, not per-colour) |
| Eval coverage | 98,791 / 98,791 plies |
| Clock coverage | 98,791 / 98,791 plies |
| Duplicate GameIds | 0 |

Every ply carries both an `[%eval]` and a `[%clk]`, in this comment format:

```
{ [%eval 0.38] [%clk 0:03:00] }
```

Mate scores render as `#N` / `#-N` from White's perspective, `#0` for a
delivered mate.

It's stored gzipped to keep the repo small. Decompress before use:

```bash
gunzip -c chess/data/jamorgan_blitz_2026_analyzed.pgn.gz > corpus.pgn
```

### The 2025 file is a different kind of thing

`jamorgan_blitz_2025_raw.pgn.gz` is every rated blitz game from calendar 2025,
pulled 2026-08-24. It is **raw** — clocks on every ply, no evals anywhere — and
the `_raw` suffix is load-bearing. Do not treat it as a second corpus or feed it
to anything that assumes `[%eval]` is present.

| | |
|---|---|
| Games | 2,529 |
| Date range | 2025-01-02 04:12:44 → 2025-12-30 20:06:06 UTC |
| Plies | 169,606 |
| Event type | `rated blitz game` (all 2,529) |
| Results | 1,266 W / 1,161 L / 102 D (raw `Result` tag, not per-colour) |
| Eval coverage | **0 / 169,606 plies** |
| Clock coverage | 169,606 / 169,606 plies |
| Duplicate GameIds | 0 |

It exists because the 2026 corpus alone shows no trend, and the longer view
explains why: mean rating climbed from 1265 (Jan 2025) to 1408 (Jul 2025) and
has been flat in a 1310–1455 band ever since. The plateau is ~13 months old and
started before the 2026 corpus begins. Anything asking "what changed" needs
2025 in frame.

Annotating all 2,529 games is ~170k plies at depth 12 — hours, not minutes.
Prefer annotating a dated slice into its own `_analyzed` file over converting
the whole thing.

**As of Aug 2026 the raw file is fully covered by slices.** Q4 2025 was
annotated last, and the arithmetic closes exactly: 375 (Q1) + 1,559 (Q2) +
363 (Q3) + 232 (Q4) = 2,529. There is no un-annotated remainder in calendar
2025. Keep the raw file anyway — it is the provenance record, and the slices
are derived from it.

### The four annotated slices

`jamorgan_blitz_2025q1_analyzed.pgn.gz` (375 games, 25,610 plies, 2025-01-02 →
2025-03-31) and `jamorgan_blitz_2025q3_analyzed.pgn.gz` (363 games, 25,019
plies, 2025-07-01 → 2025-09-30) are depth-12 annotations of two slices of the
raw 2025 file, committed so the longitudinal comparison below is reproducible
without redoing ~40 minutes of engine work. Full eval and clock coverage, no
duplicate GameIds. Q1 is the pre-climb baseline (mean rating 1317, mean
opponent 1317); Q3 is the plateau onset (1399 / 1396).

`jamorgan_blitz_2025q4_analyzed.pgn.gz` (232 games, 15,006 plies, 2025-10-05 →
2025-12-30) closes the 2025 series. Verified contents as committed:

| | |
|---|---|
| Games | 232 |
| Date range | 2025-10-05 02:45:52 → 2025-12-30 20:06:06 UTC |
| Plies | 15,006 |
| Event type | `rated blitz game` (all 232) |
| Time control | `180+2` (all 232) |
| Results | 119 W / 105 L / 8 D (from the raw `Result` tag, not per-colour) |
| Eval coverage | 15,006 / 15,006 plies |
| Clock coverage | 15,006 / 15,006 plies |
| Duplicate GameIds | 0 |
| Mean rating / opponent | 1377 / 1377 |

The corpus default filter is a **no-op** on this window — every game in
Oct–Dec 2025 is already `rated blitz game` at 180+2, so there are no arena
games, no 5+0 and no 3+0 to drop. Re-verified 2026-09-18 in a fresh sandbox
against the raw 2025 file, every row of the table and all three checks below
reproducing exactly; the raw file itself is 2,527 at 180+2 and 2 at 300+0, so
the 3+2/5+0 filter removes **zero** games from calendar 2025. Three checks
beyond the table: zero GameId
overlap with any other annotated block; ply count and the complete `[%clk]`
series byte-identical to the raw slice, so annotation added evals and touched
nothing else; and the source carried no server evals, so every eval here is
local depth-12 by construction.

It is the smallest block in the corpus (232 games against Q3's 363 and Q2's
1,559) and the thinnest quarter of 2025 — October opens on the 5th, December
stops on the 30th. Treat its intervals accordingly; see "Where Q4 2025 lands"
below for what that does and does not support. No chess.com data was exported
between 2025-01 and 2026-01, so 232 is a lower bound on games actually played
that quarter, not a census.

`jamorgan_blitz_2024h2_analyzed.pgn.gz` (651 games, 42,112 plies, 2024-08-09 →
2024-12-30) is the filtered 2024 block — 3+2 only, non-arena, well clear of the
calibration period (mean rating 1270, mean opponent 1257). It is the earliest
block worth annotating; see the 2023–2024 caveats above for why 2023 was
skipped.

Note its Sept–Dec portion is only 273 games, against 808 played on chess.com
over the same weeks. August is Lichess-heavy (378 games), but from September on
chess.com was the primary site by roughly 3:1. So 2024 H2 is a *sample* of that
period, not a census of it — which is exactly why the chess.com block below is
worth having.

`hanging.py` on the 2026 corpus reproduces 368 hits (290/78) exactly from these
scripts, so all these blocks are directly comparable. That check is the cheapest
tripwire in the repo — run it first in a fresh sandbox, before trusting anything
else a new environment produces.

### What two years actually changed

Reproduce any of this with:

```bash
python3 chess/scripts/longitudinal.py \
  2024H2=h2.pgn Q1-2025=q1.pgn Q2-2025=q2.pgn Q3-2025=q3.pgn \
  Q4-2025=q4.pgn 2026=corpus.pgn --tc 180+2
```

`longitudinal.py`'s `--tc` takes a **single** value, not the comma-separated
list `outcomes.py`/`features.py` accept. Passing `180+2,300+0` to it matches
nothing and it reports `games=0` for every block — a clean, wrong answer of
exactly the kind this README keeps warning about. The published 2026 figure of
5,517 eligible / 4.33% is the **corpus-default** scope — 3+2 and 5+0, as
`features.py` produces it; 3+2-only gives 2,640 / 4.73%.

**That figure is not what `longitudinal.py` prints with `--tc` omitted.** Aug
2026, chasing what looked like a stale number: dropping `--tc` filters on
nothing at all, so it also admits the 4 games outside the corpus default (3 at
`300+3`, 1 at `180+0`), and returns **5,529 / 4.32%**. The 12-move gap is scope,
not drift. Both numbers are correct for their own scope; quote 5,517 for the
3+2/5+0 default and say which one when quoting the other.

Drop `--tc` to check whether a finding is a time-control artifact — the script
then also prints band 26+ split by `TimeControl`.

Full six-block series, all restricted to **3+2 only**, because the one real
effect lands in the move band where formats diverge. Blunder = own move drops
the eval ≥200cp. Rates per own move:

| move band | 2024 H2 | Q1 2025 | Q2 2025 | Q3 2025 | Q4 2025 | 2026 |
|---|---|---|---|---|---|---|
| 1–12 | 3.58% [3.16, 4.00] | 3.70% [3.15, 4.24] | 3.58% [3.31, 3.85] | 3.53% [3.00, 4.10] | 3.28% [2.62, 3.99] | 3.27% [2.92, 3.63] |
| 13–25 | 10.74% [10.00, 11.46] | 11.43% [10.44, 12.44] | 10.84% [10.37, 11.34] | 11.00% [10.04, 11.99] | 11.45% [10.17, 12.74] | 9.85% [9.19, 10.52] |
| 26+ | 13.15% [12.34, 13.96] | 12.76% [11.78, 13.76] | 12.04% [11.56, 12.52] | 11.52% [10.61, 12.47] | 11.86% [10.56, 13.15] | 9.68% [9.02, 10.34] |

Earlier revisions printed this as a four-block table (2024 H2 / Q1 / Q3 / 2026);
Q2 and Q4 are now filled in. Every point estimate in the old table reproduces
exactly. The interval bounds move by up to 0.03 pp between runs because
`longitudinal.py`'s CIs are unseeded bootstraps — that wobble is the resampler,
not the data.

**Move 26+ is still the only established improvement** — ~26% relative from
2024 H2 to 2026, non-overlapping intervals end to end, against opponents who
got stronger (mean opponent Elo 1257 → 1317 → 1364 → 1396 → 1378 → 1379).

**But it is no longer strictly monotone, and the four-block table overstated
that.** The series runs 13.15 → 12.76 → 12.04 → 11.52 → **11.86** → 9.68: Q4
2025 steps back up above Q3. The two intervals overlap almost completely
([10.61, 12.47] against [10.56, 13.15]) on 4,402 and 2,387 moves, so this is
noise, not a reversal — but it is a reminder that "monotonic across all N
blocks" is a property of which blocks happened to be annotated, and the
moves-13–25 artifact recorded below is the same lesson learned the hard way.
**Quote the endpoint contrast, which is unchanged; do not quote the ordering.**

Moves 13–25 do **not** trend. A three-block read (Q1 2025 / Q3 2025 / 2026)
made this look marginally improving; adding 2024 H2 kills that, since it is
*lower* than Q1 2025. Treat 13–25 as flat. The opening never moved.

Not a format artifact: within 2026, band 26+ is 9.68% in 3+2 vs 10.43% in 5+0,
so the format with *less* clock scores better.

Everything the project actually targets stayed flat. Per eligible winning-
middlegame move (the `hanging.py` denominator: `fullmove > 12`, light npm > 14,
eval ≥ +150). Unlike the blunder table above, these are **pooled across
formats** — the effects sit at median move 20, inside the comparable window:

3+2 only, so it lines up with the blunder table:

| | 2024 H2 | Q1 2025 | Q2 2025 | Q3 2025 | Q4 2025 | 2026 |
|---|---|---|---|---|---|---|
| Eligible moves | 2,090 | 1,224 | 5,005 | 1,300 | 693 | 2,640 |
| Hanging material (0.02 floor) | 5.02% [4.11, 6.03] | 5.23% [4.00, 6.54] | 4.40% [3.84, 4.98] | 4.31% [3.23, 5.46] | 4.33% [2.89, 5.92] | 4.73% [3.94, 5.57] |
| — missed their threat | 4.02% | 4.17% | 3.10% | 3.23% | 2.89% | 3.67% |
| — hung it myself | 1.00% | 1.06% | 1.30% | 1.08% | 1.44% | 1.06% |
| Reached ≥+200 in middlegame | 54.2% | 54.4% | 50.3% | 52.1% | **43.5%** | 53.3% |
| Score from won positions | 62.5% [57.5, 67.1] | 64.3% [57.6, 70.7] | 63.2% [59.8, 66.5] | 63.2% [56.6, 69.8] | 63.9% [54.5, 73.3] | 63.2% [58.5, 67.8] |
| Eval after own move 12 | +81cp | +6cp | −19cp | +9cp | −76cp | −36cp |

All statistically indistinguishable across two years. `hung it myself` is
especially striking — 1.00 / 1.06 / 1.30 / 1.08 / 1.44 / 1.06 across 27 months,
with a six-block label-shuffle at p = 0.86 (see below).

The one cell that looks out of line is Q4 2025's **43.5%** reached. It is
mostly a composition effect and does not survive the control; see "Where Q4
2025 lands" below before quoting it.

The eval@mv12 row has intervals wide enough to be uninformative
(2024 H2 is [−18, +187]); the apparent decline tracks opponent strength rising
by ~120 Elo, not opening skill falling.

The rating climb through mid-2025 tracks the late-game accuracy gain; the
plateau since then tracks a middlegame hanging-material rate that has never
responded to anything. That is the argument for group P being deliberate
practice rather than more games — two years of play did not move it.

That argument got stronger in Aug 2026 in two ways. Q2 2025 was annotated
(1,559 games) and a game-level label-shuffle across all five blocks — 12,259
eligible moves — returned p = 0.71: no block differs from any other. The apparent
Q1→Q3 2025 drop was noise; see "Q2 2025, and why the Q1→Q3 drop was not real".
Second, the same hanging-material rate was measured on 808 concurrent chess.com
games (5.51% vs 5.48% on the date-matched
Lichess games) against opponents 516 Elo lower on the nominal scale. See "The
chess.com corpus" below — the plateau is not an artifact of one site's pool.

Q4 2025 was annotated in Aug 2026, completing the calendar-2025 series and
taking that shuffle to six blocks and 12,952 eligible moves. It returns
**p = 0.86** — the same answer on more data. See "Where Q4 2025 lands".

Caveat on all of the above: score rate sits at ~50% in every block by
construction, since Lichess matchmaking is self-correcting. Rating *level* is
the improvement metric; score rate is not, and neither is anything measured
against opponents whose strength tracks yours.

### Where the other 47% of games go, and how many wins are flags

`outcomes.py` prints the complement of the "score from won positions" row above,
using the same peak definition, so `reached` and `never reached` partition each
block exactly:

```bash
python3 chess/scripts/outcomes.py \
  2024H2=h2.pgn Q1-2025=q1.pgn Q2-2025=q2.pgn Q3-2025=q3.pgn Q4-2025=q4.pgn \
  2026=corpus.pgn \
  CC-2024Q4=cc_2024q4_analyzed.pgn CC-2026=cc_2026febapr_analyzed.pgn \
  --tc 180+2,300+0 --user-map CC-2024Q4=justinmorg CC-2026=justinmorg

# clock state for the same buckets — takes bare paths, not LABEL=path
python3 chess/scripts/clockstate.py h2.pgn q1.pgn q2.pgn q3.pgn q4.pgn corpus.pgn \
  --tc 180+2,300+0
```

Note `--tc` takes a **comma-separated list**, unlike `longitudinal.py`'s single
value, and `--user-map` sets the player per block so Lichess and chess.com can
go in one call. Scope below is 3+2 and 5+0 across all **eight** annotated
blocks — **5,636 games**, every analyzed game bar seven (4 Lichess at 5+3/3+0,
3 chess.com at 300).

| block | games | reached ≥+200 | score \| reached | score \| never reached |
|---|---|---|---|---|
| 2024 H2 | 651 | 54.2% | 62.5% | 37.1% |
| Q1 2025 | 375 | 54.7% | 64.1% | 34.1% |
| Q2 2025 | 1,559 | 50.3% | 63.2% | 36.4% |
| Q3 2025 | 363 | 52.1% | 63.2% | 36.5% |
| **Q4 2025** | **232** | **43.5%** | **63.9%** | **36.3%** |
| 2026 | 1,511 | 53.9% | 65.6% | 32.0% |
| cc 2024 Q4 | 808 | 55.6% | 63.7% | 34.7% |
| cc 2026 Feb–Apr | 137 | 51.1% | 62.9% | 38.8% |

Pooled: **63.9% [62.2, 65.6]** from 2,966 games that reached a winning position,
**35.0% [33.3, 36.8]** from the 2,670 that never did. Flat across blocks, and
the two chess.com blocks land inside the Lichess spread on both columns —
consistent with the pool-calibration result elsewhere in this README.

Adding Q4 2025 left both pooled figures unchanged to the decimal (63.9% and
35.0%) while adding 232 games. Its two score columns — 63.9% and 36.3% — are
about as close to the pooled values as a 232-game block can land. Its
**reached** column is the exception and is treated separately in "Where Q4 2025
lands" below.

Earlier revisions of this section gave that second figure as both 35.2% and
34.9%. The seven-block measured value was **34.95%** (887.5 points over 2,539
games), recomputed from `features.py`'s `games.csv`; every per-block row in the
table above reproduces exactly, before and after Q4 was added. Use 35.0%.

**Scope warning for everything below this section.** The `outcomes.py` table
above is an eight-block run. The `phases.py`, `material.py`, `features.py`,
think-time, `oppmove.py`, `firstdrop.py` and `forcingtest.py` sections that
follow are all **seven-block runs at 5,404 games and have not been re-run with
Q4 2025 in them.** Their numbers are correct as published for that scope. Do
not mix a figure from one scope into a table built at the other — that is the
same class of error as the 3+2-versus-pooled mismatch documented under
`features.py`.

#### Don't read the 35.0% as a middlegame result

It is a blend of three unrelated things, and 662 of those 2,113 games — 31% —
have **no eligible middlegame moves at all**. Those are not a middlegame state.
They split exactly evenly between two causes, and the two score nothing alike:

- 331 ended by move 13 — score **71.8%**, mostly fast wins
- 331 dropped below light npm > 14 before move 13 — score **47.1%**, early queen
  trades and mass simplification

The quick wins pull the pooled figure *up*. Split the remainder by the
middlegame **trough** — the mirror of peak, same eligibility window:

| middlegame state | games | score | W/D/L |
|---|---|---|---|
| Even (trough > −200) | 442 | 39.8% [35.5, 44.3] | 161/30/251 |
| Losing (−200 to −500) | 400 | 25.4% [21.4, 29.6] | 88/27/285 |
| Lost (≤ −500) | 609 | 10.8% [8.4, 13.4] | 64/4/541 |
| *(no eligible moves)* | *662* | *59.4% [55.8, 63.1]* | *381/25/256* |

Excluding the no-eligible games, the real "played a middlegame and never got on
top" figure is **23.9% [22.0, 25.9]** over 1,735 games, not 35.0%.

**Scope changes between the two tables above, and it is not signposted.** The
block table covers all seven annotated blocks (2,539 never-reached games); this
trough table covers the five **Lichess** blocks only, which is why it sums to
2,113. The 426-game gap is exactly the two chess.com blocks. Verified against
`features.py`: restricting `games.csv` to `site == lichess` reproduces
662 / 442 / 400 / 609 and 59.4 / 39.8 / 25.4 / 10.8% to the digit. Adding
chess.com moves the rows to 804 / 529 / 466 / 740 at 58.8 / 40.5 / 25.4 / 11.0%
— the even-middlegame leak is unchanged, so nothing here turns on it, but quote
the row with its scope attached.

The `lost (≤ −500)` row leans on evals below the depth-12 reliability line; read
it as "clearly lost". The −200 boundary is at the −2 line and is safe.

#### The even-middlegame row is a leak, and it is not a clock leak

**442 games level all the way through the middlegame — never worse than −2,
never better than +2 — score 39.8%.** Against a mean opponent Elo of 1360, with
colour balanced (230 White at 38.9%, 212 Black at 40.8%), that should be nearer
50%. It is stable across blocks: 42.6 / 43.8 / 40.1 / 42.1 / 36.7.

Time is not the explanation. `clockstate.py` on the same buckets, 3+2, median
seconds:

| bucket | mv20 (mine/opp) | mv25 | mv30 | mv40 |
|---|---|---|---|---|
| reached +200 | 104 / 119 (−14) | 72 / 94 (−19) | 46 / 75 (−21) | 26 / 52 (−16) |
| **even** | **115 / 124 (−11)** | **90 / 105 (−14)** | **71 / 89 (−15)** | **45 / 65 (−6)** |
| losing | 101 / 118 (−19) | 74 / 94 (−17) | 48 / 70 (−18) | 25 / 37 (−11) |
| lost | 101 / 121 (−18) | 72 / 94 (−19) | 51 / 70 (−14) | 28 / 46 (−6) |

In even games there is *more* clock left than in any other bucket, the deficit
against the opponent is the *smallest*, and per-move spend is *lower* (7.4s at
moves 16–20 against 8.4s in reached games). Time forfeits are 11.1% of even
games against 13.2% of reached games. The chronic ~15s deficit is a habit
present in every bucket, not something specific to these games.

#### Where they are actually lost: a level endgame

Median length of an even-middlegame game is 37 fullmoves, and 263 of the 442
enter the endgame dead level (median eval at entry −9cp), scoring 43.3%. That
generalises past the never-reached bucket. Over **all** games that reach an
endgame after move 12 (first position with light npm ≤ 14), regardless of
middlegame history:

| eval at endgame entry | all | Lichess | chess.com |
|---|---|---|---|
| winning (> +300) | 1,073 — 79.4% [77.0, 81.6] | 872 — 80.3% | 201 — 75.1% [69.7, 80.6] |
| ahead (+100 to +300) | 401 — **53.2% [48.6, 58.0]** | 334 — 52.2% | 67 — 58.2% [47.0, 69.4] |
| level (−100 to +100) | 774 — **42.7% [39.4, 46.1]** | 641 — 43.1% | 133 — 41.0% [33.1, 49.2] |
| losing (< −100) | 1,443 — 19.1% [17.1, 21.0] | 1,194 — 18.8% | 249 — 20.5% [15.9, 25.5] |

Two rows worth sitting with. A **level** endgame returns 42.7%, with the
interval clearing 50%. And a **one-to-three-pawn advantage** entering an endgame
returns 53.2% — barely better than a coin flip, and the interval covers 50%.

**It replicates across pools.** 650 of the 945 chess.com 3+2 games reach an
endgame, and the level row comes in at 41.0% against 43.1% on Lichess, against
opponents ~500 Elo lower on the nominal scale. Same relationship as the
hanging-material replication in the chess.com section. The `ahead` row is 58.2%
on chess.com against 52.2% on Lichess, but n=67 gives it a 22-point interval —
overlapping, not a difference.

Pooling formats is safe here: split by time control the level row is 42.1%
[38.0, 46.0] at 3+2 (n=529) and 47.8% [38.4, 57.1] at 5+0 (n=112), overlapping
heavily. The 5+0 estimate is too thin to rule out a format effect on its own,
and 42.1% is the conservative figure if one is needed.

This is the strongest direct evidence in the corpus for the endgame track
(groups C/B/A/D), and unlike the hanging-material finding it is not capped:
group P addresses ~24% of blunders in winning positions, whereas these two rows
together are 1,175 games, 22% of everything in scope. Note it does not overlap the
group P denominator — that gate requires eval ≥ +150 *and* npm > 14, so every
game here is outside it by construction.

The `> +300` row sits above the depth-12 reliable band. The other three are
within it.

#### The 42.7% is one number across blocks — pre-specified, null

Run 2026-09-18. **Pre-specified in `chess/scripts/eglevel_prespec.md`,
written and committed before any per-block value of this metric existed.**
Script `eglevel.py`, on the eight-block `features.py` run, gated on the
seven-block subset reproducing 5,404 games, endgame entry 1,073 / 401 / 774 /
1,443, level 42.7%, the site split 641 / 133 and the Lichess format split
529 / 112 — all pass.

```bash
python3 chess/scripts/eglevel.py /home/claude/features8   # eight-block run
```

Metric: score per game among games whose endgame-entry eval is level
(`outcomes.bucket_of`, −100 < cp ≤ +100, entry checked on every ply). Test:
`blockstats.py shuffle`'s scheme on `games.csv` — game-level label shuffle
across the seven published blocks, spread statistic, 20,000 draws, seed 23.
Q4 2025 held out as a replication block, two-sided.

| block | level-endgame games | score |
|---|---|---|
| 2024 H2 | 72 | 38.9% |
| Q1 2025 | 56 | 44.6% |
| Q2 2025 | 245 | 43.5% |
| Q3 2025 | 59 | 44.1% |
| 2026 | 209 | 43.3% |
| cc 2024 Q4 | 114 | 42.5% |
| cc 2026 | 19 | 31.6% |
| **Q4 2025 (held out)** | **35** | **47.1%** (16 W / 1 D / 18 L) |

- Seven-block spread 13.1 pp, **p = 0.70**. Min-block (cc 2026) p = 0.26,
  max-block (Q1 2025) p = 0.99 — reported, not deciding. **Null on the
  pre-specified rule** (spread p < 0.05). Lichess-only five blocks: spread
  5.8 pp, p = 0.92.
- Q4 held out: +4.4 pp against the pooled 42.7%, **two-sided p = 0.65.
  Replicates** on the pre-specified rule.

**Resolution, and it is poor — read this before quoting the null.** By
simulation at the actual block sizes, the spread test would have rejected at
80% power only if one block sat about **28 pp** (largest block, n = 245) to
**32 pp** (smallest, n = 19) away from 42.7%. Q4's replication read detects
**±23 pp** on 35 games. So the honest statement is: no block is off by
something like thirty points; a block-to-block difference of five or ten
points is invisible to this design. The cause is the spread statistic with a
19-game block in it — that block's sampling noise alone sets the null
distribution. Lesson for the next block-comparison test, recorded rather than
applied post hoc: **drop blocks under ~50 games from a spread test, or use a
statistic that weights by n.** The Lichess-only secondary, whose smallest
block is 56 games, is the better-powered read here and is also null.

**Selection caveat, and it shows up in the data.** The population is
conditioned on *reaching* a level endgame, and the road there differs by
block. The pre-spec flagged Q4's elevated early-simplification share as the
specific hazard; in the level-endgame set the effect is large: **42.9% of
Q4's level-endgame games enter the endgame at fullmove 13** (the earliest
possible ply, i.e. queenless middlegames) against **23.4%** across the seven
blocks. Q4's 47.1% is therefore partly a different population, not just a
different sample. This comparison compares destinations, not roads, and
nothing about endgame *technique* can be read off a block difference in it
even where one exists.

**What it changes: nothing.** The pooled 774 / 42.7% stands as one number,
and pooling it was legitimate. The endgame track's priority was already set
by the `material.py` benchmark argument (roughly par for the material on the
board), which this does not touch. No drill-queue change follows, and none
could during the frozen treatment block anyway.

#### Flag wins

**434 of 2,619 wins — 16.6% — are flags**, and the share is near-identical on
both sites.

`Termination` does not mean the same thing on the two sites, and getting this
wrong is silent. Lichess writes `Time forfeit`; chess.com writes free text —
`"justinmorg won on time"`, `"yossibk5 won on time"`. An equality test against
`Time forfeit` matches **zero** chess.com games and reports a clean, wrong
answer, exactly like the `CHESS_USER` failure documented below. `outcomes.py`
normalises this in `is_flag()` and hard-exits if a run finds no flag wins at
all. chess.com's `"won - game abandoned"` (27 games in the 2024 Q4 block) is a
disconnect, not a flag, and is excluded.

| | games | flag wins | as % of wins | flag losses | as % of games |
|---|---|---|---|---|---|
| 3+2 | 4,661 | 377 | 16.7% | 112 | 2.4% |
| 5+0 | 743 | 57 | 15.5% | 38 | 5.1% |

Flag *wins* are nearly format-independent. Flag *losses* are not — 2.7% vs 5.1%
is the increment doing its job. But do not read that as a clean format contrast:
the 3+2 pool here is overwhelmingly 2024–25 and the 5+0 pool is entirely 2026,
so format and era are confounded. The within-2026 split in the time-control
section above (4.55% vs 4.99%) is the controlled version and shows much less.

Most flag wins were already won. Eval from jamorgan's POV at the moment the
opponent flagged:

| final eval | all flag wins | flag wins in never-reached games |
|---|---|---|
| losing (< −100) | 111 (25.6%) | 63 (39.4%) |
| level (−100 to +100) | 68 (15.7%) | 33 (20.6%) |
| ahead (+100 to +300) | 41 (9.4%) | 13 (8.1%) |
| winning (> +300) | 214 (49.3%) | 51 (31.9%) |
| **total** | **434** | **160** |

So about a quarter of flag wins overall are rescues; half are games where the
clock and the board agreed. Inside the never-reached bucket the composition
inverts — 59% of those 140 came from level or losing positions. That is ~83
games: 12% of the wins in that bucket, and **under 2% of all games in
scope**. Flagging is not propping up the score rate.

Depth-12 caveat applies to the last row of that table only: `> +300` sits above
the reliable band, so read it as "clearly winning" rather than as an exact count.
The +200 threshold defining `reached` is at the +2 line and is safe.

### The phase map: where losses come from, end to end

`outcomes.py` answers "what happened after a winning position." `phases.py`
answers the prior question — *how are games lost at all* — by classifying every
game on three axes and reporting each cell's share of the total loss budget.

```bash
python3 chess/scripts/phases.py \
  2024H2=h2.pgn Q1-2025=q1.pgn Q2-2025=q2.pgn Q3-2025=q3.pgn 2026=corpus.pgn \
  CC-2024Q4=cc_2024q4_analyzed.pgn CC-2026=cc_2026febapr_analyzed.pgn \
  --tc 180+2,300+0 --user-map CC-2024Q4=justinmorg CC-2026=justinmorg \
  --out /home/claude/phases
```

Entry definitions are imported from `hanging.py`/`outcomes.py`, not restated, so
they agree by construction. Both detections run on **every** ply — see the
endgame-entry ply bug above. The script prints a self-check against the
published endgame-entry table and says `MISMATCH` if it fails to reproduce it;
that check passes on the seven-block run. It also hard-exits on the
`CHESS_USER` silent zero.

Scope below is the standing default: **5,404 games**, seven annotated blocks,
3+2 and 5+0. Record 2,619 W / 200 D / 2,585 L, score **50.3% [49.0, 51.6]** —
which is a matchmaking fact, not a skill measure, per the caveat above.

#### Clock state here is a ratio, and formats are pooled on purpose

This section's clock axis is **own clock against the opponent's in the same
game**, banded at ±10%. That is a deliberate exception to the time-control rule
above. The rule protects against comparing *absolute* late clocks across formats
— 3+2 floors at ~18–20s via the increment, 5+0 has no floor. A ratio never does
that, since it only ever compares two players on the same budget.

Verified before use, not assumed. Score rate by clock state at each entry:

| band | middlegame entry (up/even/down) | endgame entry (up/even/down) |
|---|---|---|
| ±5% | 53.3 / 50.7 / 43.6 | 52.7 / 48.3 / 40.2 |
| **±10%** | **54.1 / 49.6 / 42.7** | **54.1 / 46.4 / 39.8** |
| ±15% | 56.5 / 49.4 / 40.6 | 54.6 / 47.1 / 38.9 |
| ±20% | 59.2 / 49.2 / 37.8 | 56.0 / 46.2 / 38.5 |
| ±25% | 60.2 / 49.2 / 36.3 | 57.6 / 46.0 / 37.6 |

Monotone at every band, and the gap widens as the tails tighten. Split by
format at ±10%, endgame entry: 3+2 gives 53.4 / 45.2 / 39.4% (n = 893/714/1,568)
and 5+0 gives 61.5 / 50.2 / 42.4% (n = 91/207/218) — same ordering, overlapping
intervals, 5+0 a few points higher throughout on a thin sample. Nothing in this
section turns on the choice of band. Use `--clock-band` to re-cut it.

#### 1. Which phase the game ended in

`opening` = no position past move 12; `middlegame` = reached move 13 but never
light npm ≤ 14; `endgame` = an endgame entry occurred.

| phase | games | % games | score | % of all losses |
|---|---|---|---|---|
| opening | 380 | 7.0% | 73.6% | 3.8% |
| middlegame | 1,333 | 24.7% | 57.7% | 21.6% |
| endgame | 3,691 | 68.3% | 45.3% | **74.6%** |

Score falls monotonically with game length. The opening row is favourable
because it is miniatures — a game decided by move 12 usually ended on someone's
blunder and it was more often the opponent's. Do not read 73.6% as opening
strength.

**767 games have no middlegame entry**: 380 ended in the opening and 387 fell
below npm > 14 before move 13 (early queen trades). The latter appear in the
endgame tables with a blank middlegame state; `phases.csv` marks them.

#### 2. State entering the middlegame (n = 4,637)

| eval \ clock | up | even | down | **row** |
|---|---|---|---|---|
| **up** | 419 — 66.6% | 844 — 62.2% | 407 — 56.6% | **1,670 — 61.9%** |
| **even** | 393 — 48.6% | 1,052 — 47.3% | 493 — 38.6% | **1,938 — 45.4%** |
| **down** | 212 — 39.6% | 476 — 32.6% | 341 — 32.0% | **1,029 — 33.8%** |
| **col** | 1,024 — 54.1% | 2,372 — 49.6% | 1,241 — 42.7% | |

**63.0% of all losses started from a middlegame entered level or better**
(1,629 of 2,585). Same conclusion as the opening-is-not-the-problem finding
above, reached as a direct game count rather than from blunder rates.

Eval dominates clock at this point — 28 points across the eval rows against 11
across the clock columns — and the two are close to additive.

#### 3. State entering the endgame (n = 3,691)

| eval \ clock | up | even | down | **row** |
|---|---|---|---|---|
| **up** | 432 — 76.5% | 361 — 72.7% | 681 — 69.3% | **1,474 — 72.3%** |
| **even** | 203 — 50.0% | 246 — 41.1% | 325 — 39.4% | **774 — 42.7%** |
| **down** | 349 — 28.8% | 314 — 20.2% | 780 — 14.2% | **1,443 — 19.1%** |
| **col** | 984 — 54.1% | 921 — 46.4% | 1,786 — 39.8% | |

The eval rows are the published endgame-entry table with `>+300` and
`+100..+300` merged (1,073 at 79.4% + 401 at 53.2% = 1,474 at 72.3%). Nothing
new. The clock axis is the new information.

**30.5% of all losses are endgames entered level or better** (789 games); 14.3%
are endgames entered *ahead* (370). That is the endgame-technique case restated
as a loss budget rather than a score rate.

**A clock deficit is a conditional tax, not a flat one.** The up→down clock
spread inside each eval row: 7 points when winning (76.5 → 69.3), 11 when level
(50.0 → 39.4), 15 when losing (28.8 → 14.2). It costs little when the position
is already won and roughly halves the recovery rate when it is not. The single
largest cell in the loss budget is losing-eval-plus-losing-clock: 780 games,
14.2%, **25.4% of all losses**.

**It is not a flag artifact.** Flags are 5.8% of all losses (150 of 2,585), and
9.0% even within the clock-down endgame column. Over 90% of those games were
lost on the board. Consistent with the think-time result that clock pressure is
the smaller of the two effects.

#### 4. How the eval travels, middlegame entry → endgame entry

Games reaching both, n = 3,304. Cell: games, score, share of all losses.

| mg ↓ / eg → | up | even | down |
|---|---|---|---|
| **up** | 751 — 74.3% — L 6.8% | 161 — 40.7% — L 3.5% | 266 — 14.5% — L 8.7% |
| **even** | 446 — 70.6% — L 4.5% | 375 — 42.0% — L 7.9% | 604 — 20.1% — L **18.2%** |
| **down** | 140 — 75.7% — L 1.2% | 80 — 50.0% — L 1.4% | 481 — 18.8% — L 14.7% |

**The largest single flow in the corpus is level middlegame → losing endgame:
604 games, 471 losses, 18.2% of all losses.** The advantage-thrown-away path
(up → down) is 266 games and 8.7% — real, but less than half as large. That is
independent confirmation of the ~24% ceiling on group P from a different
direction: the corpus does not mostly lose won games, it mostly loses level
ones.

The middlegame leaks both ways — 446 games went level → winning and 140 losing →
winning — and only 375 of the 1,025 that entered level were still level at the
endgame. The diagonal is not stable in either direction.

#### 5. The permutation table is flat

98 occupied (phase × mg state × eg state) cells. Top 20 hold 59.3% of losses,
no single cell exceeds 5.8%, median occupied cell ~12 losses. **The marginals
carry the signal; the joint cells are too thin to interpret.** The two largest
are the same story — entered the middlegame level, entered the endgame losing
and short of time — together 331 games, 274 losses, 10.6% of all losses.

`permutations.csv` and the per-game `phases.csv` regenerate in ~90 s and are
gitignored, same policy as the `features.py` tables. Commit the script, not the
output.

#### What it does not settle

Clock state at endgame entry is measured *after* the middlegame that produced
it, so "short of time" and "had a hard middlegame" are substantially the same
event. This design cannot separate them, and the think-time section's warning
applies unchanged: **nothing here licenses moving faster.** Whether the clock
effect survives conditioning on position difficulty is untested and would need
the same direct-standardization treatment used there. Whether the level→losing
flow is a technique, time or judgment failure is open thread 2, which needs no
new data.

### Outcome vs material on the board, and the benchmark trap

`material.py` cuts the corpus on a third axis: `npm(board, "light")` — N=1, B=1,
R=2, Q=4, both sides — which runs from **24 at the starting position to 0 at
bare kings**, the same scale the endgame threshold (≤ 14) is defined on. For
each game and each level M it takes the first position where npm ≤ M and asks
how the game ended.

```bash
python3 chess/scripts/material.py \
  2024H2=h2.pgn Q1-2025=q1.pgn Q2-2025=q2.pgn Q3-2025=q3.pgn 2026=corpus.pgn \
  CC-2024Q4=cc_2024q4_analyzed.pgn CC-2026=cc_2026febapr_analyzed.pgn \
  --tc 180+2,300+0 --user-map CC-2024Q4=justinmorg CC-2026=justinmorg \
  --out /home/claude/mat
```

**Correctness anchor:** M=24 is the starting position of every game at eval 0,
so that row must hold all 5,404 games at exactly the corpus score rate. It does.
If the left edge is anything else the pass is broken, and the script says so.

#### The benchmark is not 50%. This is the whole point of the section.

The first version of this analysis compared level-position score against 50% and
reported a flat 7-point deficit at every material level. **That was wrong, and
the error is instructive enough to keep on the record.**

A level position scores 50% only within a *symmetrically selected* population,
and "reached npm M" is not one. The phase map already established that wins end
early and losses run long — opening 73.6%, middlegame 57.7%, endgame 45.3% — so
conditioning on reaching low material selects a population scoring well below
50% before the eval is mentioned at all. The correct benchmark is the score of
**every** game reaching the same level, and the finding is the difference.

| npm | reach | benchmark | level n | level | **diff** |
|---|---|---|---|---|---|
| 24 | 5,404 | 50.3% | 5,404 | 50.3% | +0.0 |
| 22 | 5,242 | 49.5% | 3,011 | 47.8% | −1.7 |
| 20 | 4,999 | 48.4% | 1,947 | 46.0% | −2.4 |
| 19 | 4,790 | 47.8% | 1,330 | 43.5% | **−4.3** |
| 18 | 4,620 | 47.8% | 1,326 | 44.1% | **−3.7** |
| 17 | 4,394 | 47.1% | 942 | 43.9% | −3.1 |
| 16 | 4,219 | 46.9% | 940 | 43.1% | **−3.8** |
| 15 | 4,011 | 46.2% | 791 | 42.9% | −3.4 |
| 14 | 3,858 | 46.0% | 800 | 43.1% | −2.9 |
| 13 | 3,663 | 45.3% | 686 | 42.8% | −2.5 |
| 12 | 3,477 | 45.1% | 692 | 43.0% | −2.1 |
| 11 | 3,280 | 44.8% | 563 | 44.7% | **−0.1** |
| 10 | 3,110 | 44.6% | 560 | 44.2% | **−0.4** |
| 9 | 2,863 | 44.2% | 442 | 42.9% | −1.3 |
| 8 | 2,655 | 44.3% | 438 | 42.4% | −1.9 |
| 7 | 2,393 | 44.1% | 334 | 47.0% | +2.9 |
| 6 | 2,167 | 43.2% | 334 | 45.1% | +1.9 |
| 5 | 1,849 | 42.7% | 259 | 41.7% | −1.0 |
| 4 | 1,571 | 42.4% | 287 | 41.8% | −0.6 |
| 3 | 1,180 | 41.6% | 147 | 40.8% | −0.8 |
| 2 | 965 | 41.9% | 134 | 40.3% | −1.6 |
| 1 | 650 | 39.4% | 104 | 41.8% | +2.4 |
| 0 | 418 | 38.3% | 76 | 46.7% | +8.4 |

The level column is flat at ~43% because two things move oppositely: the
benchmark falls steadily as material comes off, while the level score does not.
Against 50% that reads as a uniform 7-point deficit at every level. Against the
right benchmark it reads as **a 3–4 point deficit concentrated at npm 19–13 that
closes to zero from npm 11 down.**

#### What this changes

1. **The level-position deficit is a middlegame effect.** Largest at npm 19, 18,
   16 (−4.3, −3.7, −3.8); indistinguishable from zero at npm 11 and 10 (−0.1,
   −0.4). From equality, you fall behind comparable games early and then hold par
   for the rest of the game.

2. **The published 42.7% at endgame entry is not a special endgame number, but
   not for the reason first proposed.** It is the same absolute ~43% seen at npm
   18 and 16 — however at endgame entry that is roughly *par* for the material
   level, while at npm 18 the identical 43% is nearly 4 points *below* par. The
   endgame-entry level bucket looks bad mostly because every game still alive at
   that point looks bad.

3. **The dominant effect on this axis is game length, not eval.** The benchmark
   column falls monotonically 50.3% → 38.3%. That is the phase map's
   win-fast-lose-slow finding restated on the material axis, and it is larger
   than anything the eval conditioning produces.

4. **This is a point against prioritising endgame technique** (groups C/B/A/D),
   by a different argument than the one first given: from npm 11 down you already
   score at par for the material on the board.

#### The other half: what keeps the total at 50%

The level column is only a third of each row. `material.py` also prints the
`ahead` and `behind` columns, and they are where the compensation lives:

| npm | ahead n | ahead score | behind n | behind score |
|---|---|---|---|---|
| 23 | 1,406 | 62.6% | 767 | 34.6% |
| 19 | 1,918 | 68.6% | 1,542 | 25.7% |
| 16 | 1,719 | 72.3% | 1,560 | 21.2% |
| 12 | 1,379 | 74.5% | 1,406 | 17.2% |
| 8 | 1,046 | 78.4% | 1,171 | 14.5% |
| 4 | 556 | 82.1% | 728 | 12.3% |
| 2 | 357 | 86.3% | 474 | 9.0% |

Two things move monotonically as material comes off. **Conversion from ahead
climbs from 62.6% to 86.3%** — simplification does what it should when you are
the one with the edge. **Recovery from behind collapses from 34.6% to 9.0%** —
once you are worse, every trade closes a door.

You are also ahead more often than behind at most levels (1,918 vs 1,542 at npm
19). So the corpus-wide 50.3% is not "average player": it is an above-par rate
of acquiring advantages, decent conversion, and a small deficit from equality,
netting out. The `behind` collapse is the strongest case in this table for
endgame study, but note it is about *holding worse positions*, which is a
different skill from the level-endgame technique in open thread 3.

#### The clock cut

Level positions split by clock state (ratio, ±10%, the `phases.py` cut) at the
first level crossing in npm 19–4, one observation per game:

| clock | all games | all score | level n | level score |
|---|---|---|---|---|
| up | 1,211 | 56.8% | 337 | **51.6%** |
| even | 1,811 | 48.7% | 581 | **43.7%** |
| down | 1,768 | 40.9% | 412 | **36.7%** |

A 15-point spread, stable at every material level from 23 down to 5 (clock-up
level positions sit at 50–56% throughout, clock-down at 36–42%) — the script
prints that per-level breakdown so the stability claim is checkable rather than
asserted. Exposure is
lopsided: clock-down at 36.9% of crossings against clock-up at 25.3%, the
chronic deficit showing up as a volume problem.

**But the clock does not explain the deficit away.** Tightening both bands
together, the symmetric cell — level eval *and* level clock — does not close:

| eval band | clock band | n | score |
|---|---|---|---|
| ±100 | ±10% | 581 | 43.7% |
| ±50 | ±10% | 357 | 41.3% |
| ±50 | ±5% | 211 | 41.5% |
| ±25 | ±5% | 118 | 40.3% |
| ±10 | ±10% | 105 | 39.0% |

Mean clock ratio inside the "even" band is 0.9948 — half a percent, nowhere near
enough to manufacture a gap. From a dead-level position with a dead-level clock
the score is still ~41–43%. The clock reallocates the deficit rather than
accounting for it.

**Causal caution, unchanged and now more load-bearing.** Clock state at a
material crossing is downstream of the middlegame that produced it; a long think
means a hard position. The 15-point spread is equally compatible with "clock
deficits cost games" and "hard positions cost both time and games," and this
design cannot separate them. The multi-PV work already found the difficulty
interaction did not replicate. Nothing here licenses moving faster.

#### Reading the table honestly

* **~12 independent points, not 25.** Material falls in jumps, so one position is
  the first crossing for several adjacent M. Odd levels are mid-exchange, the
  even level below is the completed trade; the pairing is visible throughout
  (23/22 → 3,129 and 3,011 games at 48.0/47.8%; 21/20 → 45.7/46.0%). Local
  wiggles are noise.
* **Survivorship.** Only 29.1% of games are still present at npm 4. Different M
  are different populations, not the same games followed down.
* **Depth-12 at low material.** The ±100 band is inside the reliable range for
  middlegames, but depth 12 is genuinely weak in endgames, where a position it
  calls 0.00 can be theoretically won or lost. The npm ≤ 4 rows are the softest
  in the table for that reason on top of their sample size — the +8.4 at npm 0
  on 76 games is not a finding.
* Replication of the absolute level curve: lichess (4,459 games) and chess.com
  (945) agree within a point or two at every level; six of seven blocks fall
  between 40.8% and 46.4%. Holds at bands from ±200 down to ±10cp.
* Symmetry checks run before believing the deficit, all passed: side-to-move at
  the crossing (42–48% either way), colour (White 42.1%, Black 45.8% pooled over
  npm 20–4), mean eval inside the ±100 band (slightly *positive*, +12cp at npm
  22 falling to ~0, so it would push score up not down), and eval annotation
  coverage (100% of plies, so the eval at each crossing is that position's own
  and never stale). None of these is large enough to manufacture the effect —
  which is why the benchmark, not a measurement artifact, turned out to be the
  problem.

### Q2 2025, and why the Q1→Q3 drop was not real

Q1 2025 (5.23%) and Q3 2025 (4.31%) were annotated before Q2, and the apparent
drop between them was the only movement in the hanging-material table. It looked
like something had changed mid-2025, right where the rating plateau begins.
Q2 was annotated (1,559 games — larger than Q1 and Q3 combined) to find out
whether the change was gradual or stepped.

It was neither. Monthly, per eligible winning-middlegame move, floored:

| month | games | eligible | floored rate |
|---|---|---|---|
| Apr 2025 | 407 | 1,340 | 4.85% |
| May 2025 | 477 | 1,653 | 4.96% |
| Jun 2025 | 675 | 2,012 | 3.63% |
| **Q2 total** | **1,559** | **5,005** | **4.40% [3.84, 4.96]** |

June looks like a sharp dip. It is not one. Testing it requires correcting for
the fact that June was chosen *because* it was the lowest of three months, so
the test shuffles game-to-month labels and asks how often the **minimum** monthly
rate falls that low by chance: p = 0.13. The spread across the three months
gives p = 0.20. Both null.

**With Q2 in place, the flatness result is much stronger than before.** Five
blocks, 12,259 eligible moves:

| block | eligible | floored rate | hung it myself |
|---|---|---|---|
| 2024 H2 | 2,090 | 5.02% | 1.00% |
| Q1 2025 | 1,224 | 5.23% | 1.06% |
| Q2 2025 | 5,005 | 4.40% | 1.30% |
| Q3 2025 | 1,300 | 4.31% | 1.08% |
| Q4 2025 | 693 | 4.33% | 1.44% |
| 2026 | 2,640 | 4.73% | 1.06% |

Game-level label-shuffle, 20,000 shuffles, seed 23. Five blocks when this was
first run, six now that Q4 2025 is in (12,952 eligible moves):

| | five blocks | six blocks (with Q4) |
|---|---|---|
| hanging material | spread 0.92 pp, **p = 0.71** | spread 0.92 pp, **p = 0.86** |
| hung it myself | spread 0.29 pp, **p = 0.91** | spread 0.44 pp, **p = 0.86** |

No block differs from any other on either measure, before or after Q4. The
Q1→Q3 drop was sampling noise in two small blocks, and Q2's tight interval
anchors the middle of the series. Do not re-chase it — same category as the
moves-13–25 block-selection artifact recorded above.

Adding Q4 does not move the hanging-material spread at all: at 4.33% it lands
between Q3 (4.31%) and 2026 (4.73%), so the min and max blocks are unchanged
and Q4 is not even the extreme. Its `hung it myself` of 1.44% is the highest
of the six, which is precisely the shape of the flag Q2 raised and lost — 10
floored hits on 693 eligible moves, at p = 0.86. Not a finding; do not raise
it as one a third time.

This also **retracts a flag raised when Q2 was first measured**: Q2's `hung it
myself` rate of 1.30% looked elevated against the 1.00/1.06/1.08/1.06 of the
other blocks, and within Q2 it declined monthly (1.79 → 1.39 → 0.89). At p =
0.91 across blocks, none of that is real. Two large blocks landing high is what
noise looks like when most blocks are small.

### Where Q4 2025 lands

Q4 2025 (232 games, Oct–Dec) was annotated in Aug 2026 to close the 2025
series. It is the **smallest block in the corpus** and the thinnest quarter of
2025, so the prior expectation was wide intervals and no resolving power. That
is broadly what happened.

**On everything the project actually targets, Q4 changed nothing.**

| | Q4 2025 | six-block range | test |
|---|---|---|---|
| hanging material (floored) | 4.33% [2.89, 5.92] | 4.31 – 5.23% | spread p = 0.86 |
| — hung it myself | 1.44% [0.58, 2.45] | 1.00 – 1.44% | spread p = 0.86 |
| blunder 1–12 | 3.28% | 3.27 – 3.70% | — |
| blunder 13–25 | 11.45% | 9.85 – 11.45% | — |
| blunder 26+ | 11.86% | 9.68 – 13.15% | — |
| score from won positions | 63.9% | 62.5 – 65.6% | — |

Its hanging-material rate lands *between* Q3 and 2026, so the min and max
blocks are unchanged and the observed spread is identical at 0.92 pp — adding
a whole quarter of play moved the homogeneity result from p = 0.71 to p = 0.86
and nothing else. Its conversion rate of 63.9% is the pooled corpus figure to
the decimal. The pooled `outcomes.py` rows (63.9% / 35.0%) are unchanged with
232 more games in them.

Two things it did change, both small and both worth stating plainly:

- It puts a **non-monotone step in the move-26+ series** (Q3 11.52% → Q4
  11.86% → 2026 9.68%). The intervals overlap almost entirely; the endpoint
  contrast that carries the finding is untouched. See the blunder table above.
- Its **`hung it myself` of 1.44% is the highest of the six Lichess blocks.**
  This is the third time a newly annotated block has come in high on that
  measure, and the previous two were both retracted. Ten floored hits on 693
  eligible moves, p = 0.86. It is noise.

#### The one apparent difference, and why it is not a finding

Q4's **reached ≥+200 rate is 43.5%**, against 50.3–55.6% in every other block —
the only cell in any table where Q4 is visibly out of line. Tested the same way
`blockstats.py shuffle` works (game-level label shuffle, 20,000 draws, seed 23),
computed from `features.py`'s `games.csv`, since `blockstats.py` implements only
`hang` and `hungself` — same situation as the rarefaction tests in the
chess.com section, which it also does not implement.

Q4 was singled out **because** it looked extreme, so the minimum-block p is the
one that applies to it; the spread p is reported alongside for the "does any
block differ" question:

| metric | Q4 | others | spread p | Q4-block p |
|---|---|---|---|---|
| reached, **raw** | 43.5% | 50.3 – 55.6% | 0.020 | **0.0045** |
| games with **no eligible middlegame** | 21.6% | 12.5 – 16.1% | 0.0075 | **0.0057** (max) |
| reached, **games that had a middlegame** | 55.5% | 59.2 – 65.3% | 0.14 | **0.059** |

*(six Lichess blocks; over all eight the same three rows give 0.061 / 0.018,
0.045 / 0.026, and 0.24 / 0.12 — every one of them weaker.)*

**The raw difference is mostly composition, not conversion.** A game with no
eligible middlegame move cannot reach +200 by construction — the same
definitional trap the `material.py` benchmark section and the
`opp_created_threat` row both record. Q4 has 21.6% such games against 12.5–16.1%
elsewhere, and that gap is where the signal sits. Condition on games that
actually had a middlegame and Q4 rises from 43.5% to 55.5%, the spread test goes
null (p = 0.14), and the block-level p degrades to 0.059. The composition
difference is specifically the **early-simplification** cause, not the
short-game one: 13.4% of Q4 games drop below light npm > 14 before move 13
against 6.4–9.1% elsewhere, while games ending by move 13 are 8.2% against
6.1–7.7% — in line.

**This is not a finding, and it should not be written up as one.** Four reasons,
in descending order of how much they should bother you:

1. **It is post-hoc down two levels.** The reach% cell was spotted by eye, then
   decomposed into composition, then into a cause. Each level multiplies the
   forking paths, and none of it was pre-specified.
2. **Roughly ten metrics were examined** across `longitudinal.py`,
   `outcomes.py` and the shuffles before this one stood out. A nominal p =
   0.0057 does not survive that honestly.
3. **The controlled version is null.** The thing anyone would care about —
   whether he converted fewer games into winning positions — comes back at
   p = 0.059 / 0.12 once the mechanical part is removed.
4. **232 games, and no replication anywhere.** This is the smallest block in
   the corpus. The corpus already has three retracted findings and every one of
   them was a suggestive pattern in a small block with a plausible mechanism
   attached.

What is mildly reassuring against a one-session artifact: the elevated
no-eligible share is stable across all three months (23.8 / 20.7 / 20.8%), not
a single burst. What that does *not* do is make it replicate.

**Status: an untested flag, deliberately not added to the do-not-re-chase list
below.** That list is for hypotheses that were chased and lost. This one has
not been tested against anything independent, and the honest position is that
nobody knows. If it ever matters, the cheap version is to check opening and
early-queen-trade composition in Q4 against the adjacent quarters *from the raw
2025 file*, which needs no new engine time. **`blockstats.py` now implements
`reached`, `noelig` and `reached_mg` as game-level metrics, so the table above
is reproducible from committed tooling rather than from an ad-hoc groupby:**

```bash
python3 chess/scripts/blockstats.py shuffle \
    2024H2=h2.pgn Q1=q1.pgn Q2=q2.pgn Q3=q3.pgn Q4=q4.pgn 2026=corpus.pgn \
    --tc 180+2,300+0 --metric reached --seed 23
```

Every rate reproduces to the decimal — Q4 43.53 / 21.55 / 55.49% against the
43.5 / 21.6 / 55.5% published above, and each of the five other blocks lands on
its published value. The p-values agree to within Monte Carlo noise (0.0196
against 0.020 on the spread, 0.0050 against 0.0045 on the Q4 block, 0.0072
against 0.0075, 0.1317 against 0.14, 0.0646 against 0.059); the original run
used a different RNG stream, and none of the differences changes a conclusion.
**The controlled row stays null**, which was the thing worth confirming.

Three things changed in `blockstats.py` to make this work, all documented in
its docstring:

1. **The game metrics divide by games, not by eligible moves**, and they mirror
   `outcomes.py`'s eligibility, which has **no `cp >= 150` gate** — unlike
   `blockstats.py`'s existing `eligible` counter, which does. Reusing that
   counter would have silently redefined the metric. The two are tracked
   separately in `per_game`. Never compare a rate from one family against a
   rate from the other; the denominators are different things.
2. **`--tc` now takes a comma-separated list**, because the published Q4 table
   is a `180+2,300+0` run and the old single-value argument could not express
   it. A single value still works. `cmd_clock` stays single-tc on purpose — it
   reads the increment out of the string.
3. **`shuffle` now also prints a maximum-block p.** The `noelig` row needed it:
   Q4 is the *highest* block there, and only the minimum-block p was being
   computed, so the row could not be tested at the end it was extreme at.

**And one bug found while doing it, worth recording on its own.**
`blockstats.py`'s `CHESS_USER` guard was **dead**. It read
`if rows and not stats["matched"] and stats["games"]`, but nothing in
`per_game` ever incremented either counter — they were only touched inside
`probe()`, which populates a different dict. The guard could never fire, so
the one silent-zero this README warns about most had an inert tripwire sitting
in front of it. It now counts locally and hard-exits properly. This mattered
immediately: the game metrics run with `need_hits=False` and skip `probe()`
altogether, so the old guard would have been doubly dead on exactly the new
code path.

That is the same class of failure as everything else in this file's guardrails
list — no error, plausible output, and the only way to catch it is to check
that a known number reproduces.

Do not act on it, do not build a mechanism story around it, and do not let it
into a summary as "Q4 2025 converted fewer games."

### Q4 2025 at the pre-registered floor

Run 2026-09-18, on the rule in `chess/scripts/q4hang_prespec.md` (committed
before the number existed): Q4 read as a **held-out replication block** for
the flat hanging-material rate, at the pre-registration's own definitions —
0.05 floor, corpus-default 3+2/5+0 scope, Lichess only, six settled blocks,
`blockstats.py shuffle --metric hang --floor 0.05 --seed 23`. Two-sided on
Q4, since it was declared in advance rather than picked for being extreme.

Tripwire first: the published 3+2 / 0.02 run reproduces to the digit through
the new `--floor` default (spread 0.92 pp, p = 0.8585).

| block | games | eligible | hang, 0.02 floor | **hang, 0.05 floor** | hungself, 0.05 |
|---|---|---|---|---|---|
| 2024 H2 | 651 | 2,090 | 5.02% | **4.45%** | 0.96% |
| Q1 2025 | 375 | 1,228 | 5.21% | **4.15%** | 0.98% |
| Q2 2025 | 1,559 | 5,005 | 4.40% | **3.66%** | 1.22% |
| Q3 2025 | 363 | 1,300 | 4.31% | **3.54%** | 1.08% |
| **Q4 2025** | 232 | 693 | 4.33% | **4.04%** | 1.30% |
| 2026 | 1,511 | 5,517 | 4.33% | **3.55%** | 0.89% |

Scope is 3+2 *and* 5+0, so the 0.02 column is the `features.py` view (2026
at 4.33%, not the 3+2 table's 4.73%); it agrees with `features.py` on every
block. Six-block shuffle, 20,000 draws, seed 23:

| | 0.02 floor | **0.05 floor** |
|---|---|---|
| hang: spread | 0.90 pp, p = 0.84 | **0.91 pp, p = 0.79** |
| hungself: spread | — | 0.41 pp, p = 0.84 |
| Q4 vs other five pooled, hang | 4.33 vs 4.52%, −0.19 pp, p = 0.83 | **4.04 vs 3.76%, +0.28 pp, p = 0.73** |
| Q4 vs other five pooled, hungself | 1.44 vs 1.11%, +0.33 pp, p = 0.43 | 1.30 vs 1.03%, +0.27 pp, p = 0.51 |

**Q4 replicates on the pre-specified rule (p ≥ 0.05), and the flatness
result is unchanged at the pre-registered floor.** Two things worth having
on the record:

- **The level shift is as the label audit predicted.** Every block drops by
  0.6–1.1 pp moving from 0.02 to 0.05, the ordering barely changes, and the
  spread is identical to two decimals (0.90 → 0.91 pp). The pooled six-block
  baseline at the pre-registered floor is **~3.8%** (3.76% over the five
  non-Q4 blocks; the pre-registration's "~4.6%" was the 3+2 / 0.02 figure
  and should be read as ~3.8% now). This is the baseline the group F test
  will be computed against; it is recomputed at test time regardless.
- **Resolution.** At 693 eligible moves against ~3.8%, Q4 detects a
  difference of about **±2.0 pp** at 80% power — it could only have failed
  by reading below ~1.8% or above ~5.8%. So "replicates" means "is not
  wildly off", exactly as the pre-spec said it would. The pre-registration's
  own resolution table (1.1 pp on 3,000 moves) is the number that matters
  for the treatment block, and Q4 is not that block.
- Q4's `hungself` is again the maximum block (1.30% at 0.05, max-block
  p = 0.59), as it was at 0.02. It is noise at every floor and every scope it
  has been measured at. Do not raise it again.

This computed nothing on the treatment block, which is not in the
repository; the no-interim-look rule is untouched.

### The Jan/Feb 2026 rating peak was a random walk

*(The high is now 1520, 2026-12-18; see "Winning chances lost per move".)*

Aug 2026. On **2026-02-06 the rating hit 1508**, the all-time Lichess blitz high
across all 5,686 games in the corpus (previous best 1457, 2025-07-15; the
2023–24 file tops out at 1371). It arrived after a visible run of wins in late
January. The question this section settles: was that a genuine short spell of
better play, or the excursion a constant-strength player's rating takes anyway?

**It was the excursion. Nothing about the play changed.**

Script: `ratingexcursion.py`, written to be reusable for the next excursion —
trigger 2 under "When it is worth pulling a fresh batch" exists to flag these,
and this is what adjudicates one without annotating a new block.

```bash
python3 chess/scripts/ratingexcursion.py corpus.pgn \
    --window 2026-01-20:2026-02-14 --window 2026-02-04:2026-02-14 \
    --tc 180+2 --until 2026-04-30 --seed 23
```

Pool is 2026 at **3+2 only, through 2026-04-30** — 573 games. Cut there because
the format switches to 5+0 in May (see "Time control changed mid-2026"), and a
format change inside the baseline would confound the contrast.

#### Why the obvious test is the wrong test

**The window is selected because the results were good.** Nearly every
move-quality measure correlates with winning, so under a null of constant skill
the best-results window *still* shows better-looking quality. A plain
window-vs-rest permutation is biased toward finding improvement and cannot
answer the question. This is the same class of error as the June 2025 dip —
a bucket singled out for being extreme, then tested as though it hadn't been.

The headline test (T2) puts the selection **inside the null**: each shuffle
re-runs the same cherry-pick — find the hottest 186-game window in the shuffled
order — and measures *that* window's quality. The observed window is then
compared against windows selected the same way by luck alone. The naive test is
still printed as T3, labelled biased, so the size of the bias stays visible.

#### Pre-specified before any output was inspected

- Primary window **W1 = 2026-01-20 → 2026-02-14** (186 games), Justin's own
  description of the run. Sensitivity **W2 = 2026-02-04 → 2026-02-14** (63
  games), the excursion already tabulated under "Checking the rating trigger by
  eye".
- Primary quality metric: mean win probability lost per own move. Secondary:
  blunder rate moves 13+, blunder rate all moves, floored hanging material.
- **Decision rule: conclude "genuinely better" only if the primary metric is
  better at p < 0.05 under T2.** T3 alone is not sufficient and will not be
  quoted as evidence.

#### Results

Descriptives, W1 against the rest of the pool:

| | W1 (Jan 20 – Feb 14) | rest of Jan–Apr 3+2 | whole pool |
|---|---|---|---|
| games | 186 | 387 | 573 |
| score | 0.527 | 0.475 | 0.492 |
| mean opponent Elo | 1450 | 1370 | 1396 |
| win prob lost per own move | 0.0387 | 0.0395 | 0.0392 |
| blunder rate, moves 13+ | 9.07% | 9.72% | 9.50% |
| hanging material (floored) | 4.39% (661 elig) | 4.92% (1,381 elig) | 4.75% |

Every quality metric leans *better* in W1, and not one of them is close to
significant:

| metric | W1 | null mean | **p (T2)** | p (T3, biased) | detectable at 80% |
|---|---|---|---|---|---|
| win prob lost / move | 0.0387 | 0.0385 | **0.554** | 0.609 | 0.0028 |
| blunder rate 13+ | 9.07% | 9.26% | **0.338** | 0.331 | 1.21 pp |
| blunder rate, all | 6.85% | 7.08% | **0.214** | 0.173 | 0.81 pp |
| hanging material | 4.39% | 4.58% | **0.399** | 0.624 | 1.97 pp |

20,000 shuffles for T1, 5,000 for T2/T3, seed 23, game-level resampling.

**T1 — was the streak itself extreme?** The best 186-game stretch in the real
data scores 0.573 (2026-01-02 → 02-07). Shuffling the pool, the best window
averages 0.545 and reaches 0.578 in 5% of shuffles: **p = 0.082**. The longest
win streak, 10 games (2026-01-19 → 01-25), comes up at **p = 0.166**. Neither
is unusual for 573 games. Window-length sensitivity (k = 30/48/63/100/150/186)
gives p between 0.08 and 0.36 with no consistent pattern — the signature of
noise, not of a real hot spell.

**Elo over/under-performance.** W1 scored 52.7% against an Elo-expectation of
49.2% — **+3.4 pp, exactly 1.0 standard error**. W2 is +1.2 pp (0.2 SE). The
rest of Jan–Apr runs −2.2 pp. Net rating is **+78 in W1 and −84 over the rest**,
round-tripping to −6 across four months. Same play, rating oscillating around
it. Mean opponent Elo rising 1370 → 1450 inside the window is matchmaking
following the rating, and is what pulls it back.

#### Resolution — what this could and could not have caught

The accuracy test would have caught an improvement of **0.0028 win probability
per own move, about 3 centipawns per move near a level position** — roughly a
7% relative improvement in average move quality. Observed gap is 0.0008, about
a quarter of that. The blunder test would have caught 9.07% → 7.9%. The hanging
test is the weak one: at 661 eligible moves it could only have caught a change
of ~2 pp, i.e. 4.4% → 2.4%, so a moderate real improvement in *that* metric
would have been invisible. "No improvement" here means no improvement large
enough to matter, not proof of identity.

#### What this is good for

It converts an assumption into a measurement. The 2026-02-04 → 02-14 excursion
was already in the trigger-2 calibration table as the largest of 33 excursions
across a known-flat 13-month plateau, i.e. *assumed* to be noise because the
surrounding period was flat. It has now been tested directly and is noise.

It is also the cleanest available calibration for how loud the noise is:
**~150 rating points of movement with no detectable change in play at all.**
Quote that before reading anything into a rating swing.

No study-plan consequence. There is no February technique to recover, and group
P remains the priority.

### Complete 3+2 / 5+0 coverage, and what the beginner era shows

Aug 2026: every remaining game at **3+2 or 5+0** on both sites was annotated at
depth 12, closing the corpus for those two formats. 1,683 games / 101,171 plies,
~70 minutes single-core.

**The scope decision, stated so it is not re-litigated.** Only 3+2 and 5+0 are
in scope. Arena games are out (4 Lichess `≤1700 Blitz Arena`). Every other time
control is out and stays out: **3+0** (1,072 chess.com, 151 Lichess), **5+3**
(108 Lichess) and 300+2 (2 chess.com). 3+0 in particular is a harsher clock
regime that this project has never verified as poolable, so it would need its
own comparison rather than a row in an existing table.

**Calibration-period games are included this time**, unlike the earlier
treatment which dropped the account's first ~60 games while Lichess converged
from its 1500 default. Keeping them makes the corpus complete and turns the
exclusion into an analysis-time choice — filter on date if you want them out.
Be aware they are in there: the 2023 Lichess block opens at 2023-03-22.

| block | games | plies | window | formats | mean Elo (self/opp) |
|---|---|---|---|---|---|
| `jamorgan_blitz_2023` | 596 | 34,908 | 2023-03-22 → 2023-10-29 | 587 3+2, 9 5+0 | 926 / 931 |
| `jamorgan_blitz_2024rest` | 132 | 8,373 | 2024-01-09 → 2024-12-27 | 9 3+2, 123 5+0 | 1176 / 1178 |
| `chesscom_justinmorg_2023` | 359 | 21,143 | 2023-06-14 → 2023-11-17 | 351 3+2, 8 5+0 | 646 / 645 |
| `chesscom_justinmorg_2024janapr` | 596 | 36,747 | 2024-01-01 → 2024-04-04 | 71 3+2, 525 5+0 | 670 / 675 |

Records: 290W/269L/37D, 69W/55L/8D, 164W/183L/12D, 298W/287L/11D. All four
verified the same way as every other block — full eval and clock coverage on
every ply, ply count and the complete `[%clk]` series byte-identical to the
source slice, GameId set equal to source, zero duplicates, uniform `Event`, no
malformed eval tokens, and no server evals anywhere in the sources.

`jamorgan_blitz_2024rest` is the odd one and needs its name explained: it is the
2024 Lichess games at 3+2/5+0 that the **3+2-only** 2024 H2 block does not
carry. It is mostly 5+0, and only 4 of its games fall inside H2's Aug 9 – Dec 30
window. It is not a second sample of the same period.

#### The positive control: this metric does move

The corpus's central claim is that hanging material never responded to anything
over two years. The obvious objection is that the measure might simply be
incapable of moving — flat by construction rather than flat as a finding. The
beginner-era blocks answer that, and they are the first thing in this project
that makes the flatness result falsifiable rather than merely repeated.

Lichess, 3+2, floored hanging material per eligible winning-middlegame move:

| block | eligible | hanging | hung it myself | mean opp Elo |
|---|---|---|---|---|
| **2023** | 1,793 | **7.98% [6.75, 9.26]** | **2.68%** | 929 |
| 2024 H2 | 2,090 | 5.02% | 1.00% | 1257 |
| Q1 2025 | 1,224 | 5.23% | 1.06% | 1317 |
| Q2 2025 | 5,005 | 4.40% | 1.30% | 1364 |
| Q3 2025 | 1,300 | 4.31% | 1.08% | 1396 |
| Q4 2025 | 693 | 4.33% | 1.44% | 1378 |
| 2026 | 2,640 | 4.73% | 1.06% | 1379 |

Game-level label-shuffle, 20,000 draws, seed 23:

- six settled blocks (2024 H2 onward): spread 0.92 pp, **p = 0.86**
- **add 2023: spread 3.67 pp, p = 0.0030**
- `hung it myself`, same two runs: **p = 0.86** → **p = 0.0066**

So the instrument detects a ~450-Elo difference in skill at p = 0.003 on the
same test that returns 0.86 across the whole settled era. **The flatness result
is a real null, not an insensitive measure.** That is the entire value of these
blocks and it is worth more than the extra sample size.

What it is **not**: evidence that anything he did moved the rate. This contrast
is a 900-Elo player against a 1370-Elo player, which is a statement about the
gap between beginner and settled play, not about training. Nobody should read
"the rate fell from 7.98% to 4.5%" as an achievement to repeat — the rating
climb over that span is the thing being described, and this is one more view of
it.

The chess.com series leans the same way and **does not reach significance on its
own**: 7.65% (2023) / 7.09% (2024 Jan–Apr) / 5.51% (2024 Q4) / 4.95% (2026),
spread p = 0.38, `hungself` p = 0.11. The two early blocks are 351 and 71 games
at 3+2, so this is underpowered rather than contradictory. Do not describe the
positive control as "replicating across pools" — one site carries it.

The 5+0 material, for the record, since it is new to the corpus at this volume:
chess.com Jan–Apr 2024 at 5+0 is 2,074 eligible moves at 6.56% floored
(`hungself` 2.03%); Lichess 2024 at 5+0 is 502 eligible at 4.58%
(`hungself` 1.79%). Both sit with their own era rather than with their format,
which is what the pooling default predicts.

### Clock spend is a property of the player, not the site

Both sites were 3+2 in the date-matched windows, so per-move time spend compares
directly and needs no evals. Mean seconds per own move, Sept–Dec 2024:

| moves | 1–5 | 6–10 | 11–15 | 16–20 | 21–25 | 26–30 | 31–35 |
|---|---|---|---|---|---|---|---|
| Lichess | 2.2 | 5.2 | 7.6 | 7.9 | 6.9 | 5.8 | 4.2 |
| chess.com | 2.2 | 5.3 | 7.7 | 8.4 | 7.3 | 5.7 | 3.9 |

Band for band, indistinguishable. The spend peak at moves 11–25 — the standing
clock-management question — is a habit, not an artifact of one site's interface
or pool. Reproduce with `blockstats.py clock`.

### Reproducing the statistics

`longitudinal.py` gives per-block rates with bootstrap CIs. It does not give
significance, and reading it off overlapping CIs is unreliable. `blockstats.py`
does the tests; every p-value in this README comes from it, with the seed noted.

It carries two families of metric with **different denominators**: `hang` and
`hungself` are per eligible winning-middlegame move, while `reached`, `noelig`
and `reached_mg` are per game and mirror `outcomes.py`'s eligibility (no `cp`
gate). Do not compare across the families.

`--floor` (added 2026-09-18) sets the win%-error floor for `hang`/`hungself`.
It defaults to **0.02**, the value every table and p-value in this file was
published at, so existing invocations are unchanged — verified: the six-block
3+2 run below still returns spread 0.92 pp, p = 0.8585. **`--floor 0.05` is
the pre-registered outcome floor** and is the invocation the group F test
must use; see "Q4 2025 at the pre-registered floor" for the baseline blocks
at that setting. The flag changes only which hits count, never eligibility.



```bash
# do any of the six Lichess blocks differ?  spread 0.92 pp, p = 0.86
# (five blocks, before Q4 2025 was annotated, gave the same spread at p = 0.71)
python3 chess/scripts/blockstats.py shuffle \
    2024H2=h2.pgn Q1=q1.pgn Q2=q2.pgn Q3=q3.pgn Q4=q4.pgn 2026=corpus.pgn \
    --tc 180+2 --metric hang --seed 23

# was the June 2025 dip real?  minimum-block p = 0.13, spread p = 0.20
python3 chess/scripts/blockstats.py shuffle \
    Apr=li_202504.pgn May=li_202505.pgn Jun=li_202506.pgn \
    --tc 180+2 --metric hang --seed 17

# lichess vs chess.com, date-matched:  hungself +0.53 pp, p = 0.10
python3 chess/scripts/blockstats.py pools \
    '2024:li=h2_sepdec.pgn' '2024:cc=cc_2024q4_analyzed.pgn' \
    '2026:li=li_2026febapr.pgn' '2026:cc=cc_2026febapr_analyzed.pgn' \
    --tc 180+2 --metric hungself --seed 41 --user-map li=jamorgan cc=justinmorg
```

Two rules the subcommands encode, both learned the hard way here:

- **`shuffle` reports two p-values.** Use the minimum-block one when a block was
  singled out *because* it was extreme; use the spread one to ask whether any
  block differs at all. Quoting the wrong one is how the June dip nearly became
  a finding.
- **`pools` shuffles within window.** Never compare a pooled multi-year baseline
  against a date-specific block. Doing so absorbs between-block noise into the
  contrast; it turned p = 0.10 into p = 0.031 once already.
- **`shuffle` takes one `--user` for all blocks; only `pools` accepts
  `--user-map`.** Passing `--user NAME=account` to `shuffle` does not error — it
  sets the username to the literal string `NAME=account`, every game fails the
  match, and the run dies with a `KeyError` on the first block name while
  printing a table header first. For an all-chess.com `shuffle`, set
  `CHESS_USER=justinmorg` (or `--user justinmorg`) for the whole invocation.
  Mixed-site comparisons have to go through `pools`.

Eligibility mirrors `longitudinal.py` exactly, so block rates printed by the two
scripts agree. Note the diversity tests in the chess.com section used
rarefaction on top of permutation, since those metrics depend on sample size;
`blockstats.py` does not implement that, and the rates it handles do not need it.

### A cross-pool difference that did not hold up

Recorded because it was pushed as suggestive and then failed a better test.

Pooling the five Lichess blocks (licensed by the homogeneity result above)
against the chess.com Sep–Dec 2024 block gave `hung it myself` 1.15% vs 1.66%,
+0.51 pp, p = 0.031, while overall hanging material did not differ. The obvious
follow-up was a second, independent chess.com sample, so Feb–Apr 2026 was
annotated (137 games).

It came in *higher still* — 2.86% [1.52, 4.38] — which looked like confirmation.
It isn't. Two date-matched windows, permuting pool labels **within** window so
that time cannot stand in for pool:

| window | pool | games | eligible | hanging | hung it myself |
|---|---|---|---|---|---|
| 2024 Sep–Dec | Lichess | 273 | 821 | 5.48% | 1.22% |
| 2024 Sep–Dec | chess.com | 808 | 2,650 | 5.51% | 1.66% |
| 2026 Feb–Apr | Lichess | 433 | 1,506 | 5.25% | 1.39% |
| 2026 Feb–Apr | chess.com | 137 | 525 | 4.95% | 2.86% |

- hanging material: cc − li = +0.09 pp, **p = 0.88**
- hung it myself: cc − li = +0.53 pp, **p = 0.10**

The direction is consistent across both windows (+0.44 and +1.47 pp), but it is
not significant once time is controlled.

**A third window closed this further (Aug 2026).** Annotating the 2023 blocks on
both sites made a Jun–Jul 2023 window available — the only period before 2024
where both accounts were active — so the test now runs on three windows:

| window | pool | games | eligible | hanging | hung it myself |
|---|---|---|---|---|---|
| **2023 Jun–Jul** | **Lichess** | **432** | **1,346** | **7.43%** | **2.38%** |
| **2023 Jun–Jul** | **chess.com** | **225** | **590** | **7.46%** | **3.05%** |
| 2024 Sep–Dec | Lichess | 273 | 821 | 5.48% | 1.22% |
| 2024 Sep–Dec | chess.com | 808 | 2,650 | 5.51% | 1.66% |
| 2026 Feb–Apr | Lichess | 433 | 1,506 | 5.25% | 1.39% |
| 2026 Feb–Apr | chess.com | 137 | 525 | 4.95% | 2.86% |

- hanging material: cc − li = **−0.36 pp, p = 0.55**
- hung it myself: cc − li = **+0.33 pp, p = 0.41** (was +0.53 pp, p = 0.10)

Adding the window **weakened** the `hungself` contrast rather than sharpening
it — the effect size fell by nearly half and p went from 0.10 to 0.41. The
direction is still positive in all three windows (+0.68, +0.44, +1.47 pp), but a
difference that shrinks as data arrives is behaving like noise, not like a real
effect waiting for power.

The 2023 window is also a **third independent replication of the
hanging-material equivalence**, and the most surprising one: 7.43% against
7.46%, with the two accounts at ~929 and ~646 nominal Elo. The cross-pool rate
agreement holds at the beginner end of the range as well as the settled end.

The window is deliberately cut to Jun 14 – Jul 31 rather than to the full
overlap of the two blocks. chess.com has no games Aug–Oct 2023, so a Jun–Oct
window would compare four Lichess months against two chess.com ones and
re-introduce exactly the time-leakage this test exists to prevent. The looser
cut gives +0.30 pp at p = 0.46 — same conclusion, worse hygiene.

**Why the pooled test overstated it.** Pooling the whole Lichess corpus put the
baseline at 1.15%, but the two date-matched sub-windows sit at 1.22% and 1.39%.
The homogeneity result says that spread is noise — which is exactly the point:
it is noise the pooled comparison silently absorbed into the *contrast*.
Homogeneity licenses pooling for comparisons *between* Lichess blocks. It does
not license using a pooled Lichess baseline against a block drawn from specific
weeks. Match the dates.

**Status: still open, leaning null, and no longer cheaply advanceable.** The
422 previously un-annotated chess.com 3+2 games have since been annotated, with
533 more at 5+0, taking chess.com from 3,175 to 6,511 eligible moves — roughly
double — and the contrast got *smaller*. There is nothing left to annotate at
these formats on either site.

What remains is 1,072 chess.com games at **3+0**, which is not verified as
poolable and would need that verification first. Beyond that this needs new
chess.com 3+2 play, not new analysis of existing games. Given that doubling the
sample roughly halved the effect, the honest expectation is that there is
nothing here.

One observation worth keeping, on small numbers: in the 2026 chess.com block the
composition inverts — 15 of 26 floored hits are `hung it myself` against 11
`missed their threat`. Every other block measured, on either site, is roughly
3:1 the other way. It was flagged as the thing to look at first if more
chess.com data arrived, so: **it arrived, and it half-holds.** The Jan–Apr 2024
3+2 block also inverts (11 `hung it myself` against 9 `missed their threat`,
on 20 floored hits), but the 2023 block does not (29 against 46, the usual
direction) and neither does the same period's 5+0 material (42 against 94).
Two small inverted blocks out of five is not a pattern; it is what 20-hit
samples do. Treat the inversion as unexplained and uninteresting until some
block with real weight shows it.

### The 2023–2024 file needs filtering before use

`jamorgan_blitz_2023_2024_raw.pgn.gz` is every rated blitz game from
2023-03-19 to 2024-12-30, pulled 2026-08-24. Raw — clocks on every ply, no
evals. **Do not use it whole.** Four things have to be handled:

| | |
|---|---|
| Games | 1,642 |
| Date range | 2023-03-19 20:13:01 → 2024-12-30 17:54:29 UTC |
| Plies | 101,388 |
| Event type | 1,638 `rated blitz game` + 4 `≤1700 Blitz Arena` |
| Results | 823 W / 747 L / 72 D (raw `Result` tag) |
| Eval coverage | **0 / 101,388 plies** |
| Clock coverage | 101,388 / 101,388 plies |
| Duplicate GameIds | 0 |

**1. The first ~60 games are rating calibration, not play.** The account opens
at Lichess's default 1500 and falls to ~820 within 40 games. Mean absolute
rating change per game: ±51.1 over games 1–20, ±13.6 over 21–40, ±7.8 over
41–60, then ~±5–6 from game 61 on. Lichess does **not** mark these provisional
in the PGN — no `?` on the Elo tags — so the only signal is the change
magnitude. Including them makes April 2023 (mean 818) look like a collapse from
March (mean 1137) when it is just the system converging.

**2. Coverage is scattered, not continuous — but this is not inactivity.**
Zero games in Nov–Dec 2023 and Mar–May 2024; June 2024 has one. It is tempting
to read that as ~17 months of activity inside a 22-month window. That reading
is **wrong**: the chess.com export (see below) shows 463 games in Nov 2023 and
2,517 in Jan–May 2024, against 196 on Lichess over that same Jan–May stretch.
The gaps are platform switches, not breaks in play. Treat every Lichess volume
figure as a lower bound on what was actually played, and see the chess.com
section for which windows are recoverable.

**3. Four time controls, two of them absent from every later file.** 3+2
(1,247), 3+0 (151), 5+0 (136), 5+3 (108). The pooling default documented below
was verified for 3+2 vs 5+0 only. 3+0 is a harsher clock regime than anything in
2025–2026 and is concentrated in Jan–Feb 2024.

**4. Four arena games.** Both other files are 100% `rated blitz game`; filter
`Event` to match.

After filtering to 3+2, non-arena, post-calibration, two clean blocks remain:
2023 Apr–Jul (~495 games, rating ~820 → 1000) and 2024 Aug–Dec (651 games,
rating ~1234 → 1301).

**Both are now annotated, and so is everything else at 3+2 or 5+0 in this
file** — see "Complete 3+2 / 5+0 coverage" above. `jamorgan_blitz_2023` (596
games) and `jamorgan_blitz_2024rest` (132) between them cover every non-arena
3+2/5+0 game the 2024 H2 block does not. Points 1 and 4 above still describe the
raw file, but they are now **analysis-time** filters rather than reasons to skip
data: calibration games are deliberately included in the 2023 block, so exclude
them by date if a question needs them out, and the 4 arena games are excluded
from the annotated blocks entirely.

The earlier reason for skipping 2023 — that 800–1000 Elo is just a beginner
improving and says little about the plateau — was right about the plateau and
wrong about the value. It says nothing about *why* the plateau exists, but it
turned out to be the only available positive control on whether the
hanging-material measure can detect change at all. See "The positive control:
this metric does move".

### Time control changed mid-2026

The 2025 and 2026 files span different time controls. 2025 is essentially all
3+2 (2,527 of 2,529). 2026 is roughly half each — 3+2 through April, 5+0 from
May onward, with the switch complete by August. (2023–24 is messier still; see
above.)

**Default: pool them.** Verified on the 2026 corpus, where both formats have
~750 games:

- Opening-phase eval after move 12 is indistinguishable: +49cp [28, 71] in 3+2
  vs +60cp [39, 81] in 5+0; share at ≤−100cp is 22.4% vs 19.8%. Fully
  overlapping.
- Seconds spent per move is near-identical through move 25 (peak 8.4s vs 7.8s
  at moves 16–20). Clock *behaviour* is format-independent; only the budget
  differs.
- 75% of group P positions are at move ≤25, 90% at ≤30 — inside the comparable
  window.

**Exception: clock state past move ~25–30.** The 3+2 increment floors the median
clock at ~18–20s from move 40 on; 5+0 keeps a larger cushion but has no floor
(10th percentile at move 60 is 3s). Losses on time are similar in both (4.55%
vs 4.99%) by different mechanisms. Split by `TimeControl` for anything
clock-dependent late in the game, and check CI overlap before pooling.

## The chess.com corpus

`justinmorg` on chess.com is the same player. The account predates nothing —
Lichess starts 2023-03-19, chess.com 2023-06-14 — but it ran *concurrently* with
Lichess for most of the project's history, and during several stretches it was
the primary site. Any question of the form "what was he doing in <month>" needs
both.

Raw monthly exports are pulled from chess.com's archive endpoint and filtered
with `chesscom_filter.py`:

```bash
python3 chess/scripts/chesscom_filter.py cc_blitz.pgn ChessCom_justinmorg_*.pgn
```

The raw exports mix everything the account played that month into one file, and
three of those things will silently corrupt any analysis:

1. **Time-control classes have separate rating pools.** Blitz, bullet and rapid
   each carry their own chess.com rating. Pooling them makes the Elo tags
   meaningless — including rapid made April 2024 read as Elo 972 when the blitz
   rating that month was 686. The filter keeps blitz only, classed by
   `base + 40*increment` (<180s bullet, 180–599s blitz, ≥600s rapid).
2. **Within blitz, formats do share one pool.** Verified: in months mixing 3+0,
   3+2 and 5+0, mean Elo per format sits within ~10–30 points, and the mean
   absolute rating change between consecutive games is the same whether the
   format switched or not (7.4 vs 7.9). So the blitz set is one continuous
   rating series and can be treated as such — but see the 3+0 caveat below.
3. **Variants and daily games are in there.** 29 variant games (Crazyhouse,
   Three-Check, Chess960) and 4 correspondence games, all dropped by `Event`.

### Verified contents of the filtered blitz set

Stored as `chesscom_justinmorg_blitz_raw.pgn.gz`: 2,977 games, 184,408 plies,
2023-06-14 → 2026-04-01, deduped on game id, no evals. Same relationship to
`chesscom_justinmorg_2024q4_analyzed.pgn.gz` as the Lichess `_raw` files have to
their analyzed slices — the 811 analyzed ids are a strict subset. Keep raw play
here rather than only in the monthly exports; the exports are not in the repo.

By block, with 3+2 counts:

| block | games | plies | formats | notes |
|---|---|---|---|---|
| 2023 Jun–Nov | 362 | 21,312 | 351 at 3+2 | **annotated** (359 incl. 5+0) — pre-repertoire, Englund absent entirely, Caro 16% in Jun–Jul |
| 2024 Jan–Apr | 1,667 | 100,969 | 1,071 at 3+0, 525 at 5+0 | **3+2 and 5+0 annotated** (596); the 3+0 remainder is not | 
| 2024 Sep–Dec | 811 | 52,097 | 808 at 3+2 | **annotated** — see below |
| 2026 Feb–Apr | 137 | 10,030 | all 3+2 | concurrent with the 2026 corpus |

Nothing between 2025-01 and 2026-01 was exported. A July 2025 file exists (~6
games at Elo 754–827) but failed to transfer three times; it is not in this set.

The Jan–Apr 2024 block was the largest single body of unanalysed play anywhere
in this project, and it fills a genuine Lichess hole. Its 3+2 (71) and 5+0 (525)
games are now annotated as `chesscom_justinmorg_2024janapr`. What is left of it
is **1,072 games at 3+0**, the one clock regime this project has never verified
as poolable — that remainder still needs its own comparison, not a row in the
existing table.

**Every 3+2 and 5+0 game on either site is now annotated.** The un-annotated
remainder across the whole project is exactly the formats deliberately out of
scope: 3+0 (1,072 chess.com, 151 Lichess), 5+3 (108 Lichess), 300+2 (2
chess.com) and 4 Lichess arena games.

### `chesscom_justinmorg_2024q4_analyzed.pgn.gz`

811 games, 52,097 plies, 2024-09-02 → 2024-12-27. Depth-12, same engine and
output format as every other analyzed file.

| | |
|---|---|
| Games | 811 |
| Plies | 52,097 |
| Event type | `Live Chess` (all 811) |
| Time control | 808 at 180+2, 3 at 300 |
| Results | 413 W / 371 L / 27 D (raw `Result` tag, not per-colour) |
| Eval coverage | 52,097 / 52,097 plies |
| Clock coverage | 52,097 / 52,097 plies |
| Duplicate GameIds | 0 |
| Mean rating / opponent | 774 / 774 |

It was annotated because it is date-matched to the Sept–Dec portion of the
2024 H2 Lichess block, at the same time control, in a different pool — making it
a direct replication test of the finding this whole project rests on.

**It replicates.** Restricted to 3+2, Sept–Dec 2024 both sides:

| | Lichess | chess.com |
|---|---|---|
| games | 273 | 808 |
| eligible winning-middlegame moves | 821 | 2,650 |
| hanging material (0.02 floor) | 5.48% [4.02, 7.06] | 5.51% [4.64, 6.38] |
| blunder rate, moves 1–12 | 3.80% | 3.79% |
| blunder rate, moves 26+ | 12.65% | 13.51% |
| reached ≥+200 in middlegame | 53.5% | 55.6% |
| score from won positions | 61.3% | 63.7% |
| mean opponent Elo | 1290 | 774 |

A 516-point nominal rating gap and effectively identical error rates. Two
consequences worth keeping:

- The plateau is **not a Lichess matchmaking artifact**. It reproduces in an
  independent pool.
- The gap between the two account ratings is **pure pool calibration**. Do not
  read a chess.com Elo as a weaker version of the player; read it as the same
  player on a different scale.

The chess.com blitz series independently shows the same shape over three years
(≈616 mid-2023 → 825 end-2024 → 906 early-2026): a climb through 2024 and a much
shallower stretch after. That is a second, independent sighting of the plateau.
Treat the 2026 figures with care, though — the account was dormant for ~14
months and the first ~20 games back are rating-deviation reconvergence (mean
|delta| 15.8, settling to ~7.2), the same class of artifact as the 2023 Lichess
calibration note above.

**One thing that may not replicate, and it has weakened.** `hung it myself`
comes in at 1.66% [1.21, 2.19] on chess.com. When this was written the Lichess
comparison was 1.00 / 1.06 / 1.08 / 1.06 across four blocks and the chess.com
interval's lower bound cleared three of those four point estimates. With Q2 and
Q4 2025 annotated the Lichess series is **1.00 / 1.06 / 1.30 / 1.08 / 1.44 /
1.06** and that lower bound now clears only four of six — Q2 (1.30%) and Q4
(1.44%) sit above it. The date-matched Lichess figure of 1.22% [0.49, 2.07]
overlapped it already. So this remains a flag to watch as more chess.com blocks
are annotated, and it is a weaker one than it looked: the apparent Lichess
"stability" it was contrasted against was partly an artifact of which four
blocks existed at the time. A six-block shuffle on `hungself` returns p = 0.86,
so the Lichess spread itself is noise — which cuts both ways, but it means the
1.00–1.08 band was never the right thing to measure chess.com against.

### Two format differences from the Lichess files

**Clocks carry tenths.** chess.com emits `0:03:02.6` where Lichess emits
`0:03:00`. These are kept as-is — no script in this pipeline parses `[%clk]`, and
the precision is real information for clock work. So a comment in a chess.com
file reads:

```
{ [%eval 0.34] [%clk 0:03:02.6] }
```

**`GameId` is injected.** chess.com does not emit one, but `annot_inc.py`
resumes by it, `merge.py` dedupes by it, and the drill tick keys are
`{mode}-{gid}-{ply}`. `chesscom_filter.py` writes `cc` + the numeric id from the
`Link` tag, e.g. `cc109056146404`. Deliberately: no hyphen, so it cannot corrupt
a tick key; the `cc` prefix makes provenance visible at a glance in stored
progress; 14 chars against Lichess's 8, so collision is impossible.

### Two hypotheses this corpus tested and did not support

Both were long-standing intuitions about chess.com vs Lichess. Neither survived.

**"I play worse on chess.com."** Disproved for playing *strength*: the Sept–Dec
2024 replication above shows identical error rates, blunder profile and
conversion across the two pools. What that does not rule out is a difference in
some period not yet measured — the test is date-matched to one window. The
516-point rating gap is pool calibration, nothing more.

**"chess.com players play more diverse positions."** Tested on 1,651
date-matched games — Sept–Dec 2024 (273 Lichess / 808 chess.com) and Feb–Apr
2026 (433 / 137), 3+2 only. Diversity was computed from the *moves*, not from
`ECO`, because the two sites classify openings with different books and the tags
are not comparable. Stratified permutation test, 400 permutations, rarefied to
250 games per stratum, permuting within window so period cannot leak in:

| metric | Lichess | chess.com | p | detectable at |
|---|---|---|---|---|
| distinct positions at ply 6 | 46.8% | 46.9% | 0.97 | ±5.1pp |
| distinct positions at ply 10 | 78.3% | 78.4% | 0.98 | ±4.6pp |
| distinct positions at ply 16 | 97.6% | 96.7% | 0.48 | ±2.2pp |
| opponent's 1st move, distinct | 7.5 | 6.8 | 0.55 | ±2.2 |
| opponent's 1st move, norm. entropy | 0.53 | 0.48 | 0.17 | ±0.07 |
| median divergence ply | 8.0 | 8.4 | 0.29 | ±0.75 |

Nothing significant; the last column is the point, since a null result is only
worth anything with a stated resolution. A difference of ~11% relative in
early-position variety would have surfaced. Every estimate that leans at all
leans toward *Lichess* being marginally more varied.

The other reading of "diverse" — messier positions rather than wider openings —
was tested separately on eval volatility (cp per ply, moves 13–25), material
imbalance at move 20, non-pawn material at move 20, queens-off-by-move-20 rate
and game length. All null.

**The intuition is real, but it is about `justinmorg`, not his opponents.**
Repertoire adherence by era, both sites, 3+2 only:

| block | London as White | Caro + Englund as Black |
|---|---|---|
| 2023 Jun–Jul | 79% cc / 84% li | **16% cc / 13% li** |
| 2024 Sep–Dec | 88% / 92% | 91% / 87% |
| 2026 Feb–Apr | 91% / 90% | 89% / 90% |

In mid-2023 the Black repertoire was essentially absent — Englund appears once
in 212 Lichess games. It locked in some time between mid-2023 and Sept 2024. The
chess.com game set is weighted toward that unsettled era while the Lichess
corpus is weighted toward 2025–26, so chess.com genuinely does hold more varied
positions *in memory*. The near-identical 2023 figures on both sites are what
rule out the opponent explanation.

Methodological note for anyone re-running this: rarefaction CIs are useless when
the subsample approaches the pool size. Drawing 263 games from a pool of 273
returns nearly the same games every time, which produced spuriously tight
Lichess intervals on the first pass and an apparent Lichess-is-more-diverse
effect that vanished once a permutation test replaced it. Permute group labels;
don't compare rarefaction intervals across unequal pools.

### `CHESS_USER` — read this before running anything on chess.com data

`hanging.py` and `longitudinal.py` identify the player by username and **skip
every game that doesn't match**. Both defaulted to a hardcoded `jamorgan`, so
pointing either at chess.com data produced a clean, silent zero.

Both now read the `CHESS_USER` environment variable, defaulting to `jamorgan`:

```bash
CHESS_USER=justinmorg python3 chess/scripts/hanging.py cc_2024q4.pgn light
CHESS_USER=justinmorg python3 chess/scripts/longitudinal.py CC=cc_2024q4.pgn --tc 180+2
```

`hanging.py` additionally hard-exits if a file yields games but no matching ones,
rather than reporting an empty result. Verified behaviour-neutral for the
Lichess path: it still reproduces 368 hits (290/78) on the 2026 corpus exactly.

Group P drills are still built from Lichess positions only. Mixing pools into
the drill set is a live decision, not something the current
`build_drills2.py` does — and it would change the counter denominator, so read
the tick-key section before attempting it.

## Every eval is local depth-12 Stockfish 16

The whole corpus is uniform local analysis at depth 12 — **no Lichess server
evals anywhere.** Keeping it uniform is the point: mixed analysis depths make
threshold-crossing statistics meaningless, since a position's eval would depend
on whether Lichess happened to have analysed that game.

So if a fresh download arrives with server evals attached, **overwrite them with
`annotate.py` rather than keeping them.** `annotate.py` already does this — it
replaces any existing `[%eval]` and preserves the `[%clk]`.

### Depth-12 caveat

Depth 12 is reliable at the **+2** threshold. It is **noticeably noisy at +5**,
because positions that far ahead tend to be tactical, and tactical positions are
exactly where shallow search misjudges. Roughly **6% of plies flip across the +5
line** between depth 12 and deeper analysis.

Practical rule: any finding that leans on +5 should be re-checked at higher
depth on the specific positions involved. Findings at +2 can be taken at face
value.

### Individual evals can also just be wrong

Separate from depth noise: a small number of `[%eval]` values in the annotated
files are simply corrupt — not a shallow-search misjudgment but a number that
no engine at any depth produces for that position. Found Aug 2026 by reading a
group R card that looked wrong: game `bdWcvWUA` ply 25 (13.Bf3) carries −602,
while fresh Stockfish gives −0.17 at depths 12, 16 and 20, and the corpus's own
next own-move row snaps back to +31. The game was won, peak +546. One bad
number invented a permanent 650cp collapse.

Rate, measured rather than assumed: re-evaluating the position after the played
move for all 330 thread-2 judgment positions found **one** gross disagreement —
this one, off by 585cp. The next-largest gap was 145cp, ordinary depth-12
wobble. So roughly 0.3%, and no published figure moves when it is dropped (H2
shifts ~0.1 pp; the thread 2 shares not at all). **Deliberately not fixed** — no
blacklist, no re-annotation. At this rate the machinery would cost more than the
error.

What this does mean:

* A single position that looks obviously wrong probably *is* wrong. Check it
  against a live engine before theorising about it.
* Don't build an argument on one position. Every finding in this README rests on
  hundreds of rows, where a 0.3% artifact rate is harmless.
* If a future analysis ever does turn on individual plies, audit first — the
  fresh-eval comparison above is a few minutes of engine time.

## Update procedure

### When it is worth pulling a fresh batch

Written Aug 2026, because "download the newest games" is the default reflex and
it is usually **not** worth doing. A new block costs engine time and, worse,
adds another opportunity to find a spurious difference — the corpus already has
three retracted findings and one untested flag, every one of them from a small
block. Q4 2025 is the cautionary case: 232 games bought a hanging-material
interval of [2.89, 5.92] and resolved nothing.

Current baseline for the arithmetic: **~190 games/month** (2026 average; recent
months run 190–325) and **~3.3 eligible winning-middlegame moves per game.**

**Pull a fresh batch when any one of these is true:**

1. **Volume.** ~900+ new games since the last block, which is ~3,000 eligible
   moves — the point at which a block gets a ±0.6 pp interval and can actually
   sit in the flatness table. At current volume that is **roughly 5 months of
   play.** Below ~450 games (~1,500 eligible, ±0.9 pp) a new block cannot
   distinguish anything from the existing 4.3–5.2% band and should not be
   annotated as a separate block at all — fold it into the next one.
2. **Rating regime change.** The rating leaves the **1310–1455** plateau band
   and stays out. Stated so it can be checked by eye, without computing
   anything — see "Checking the rating trigger by eye" below. This is the one
   trigger that justifies a small block, because a regime change is worth
   measuring even at low precision.
3. **A specific question needs it.** Not "let's see if anything changed" — an
   open thread that a new block would actually settle.

**Do not pull a batch just because time has passed.** As of 2026-08-19 the
trailing-200 mean is **1370**, dead centre of the band, and 2026's monthly means
run 1419 / 1454 / 1395 / 1353 / 1310 / 1362 / 1401 / 1368 — the full width of
the band, oscillating, no trend. Movement inside that band is not a signal; the
band *is* the signal, and it has been flat for ~13 months.

### Checking the rating trigger by eye

Trigger 2 was originally written as "trailing-200-game mean leaves the band,"
which is correct and useless — nobody can compute a trailing-200 mean from
the Lichess profile page, and no session of this project has network access to
Lichess or chess.com to compute it either (both hosts are blocked by the
environment's egress policy). Restated as something checkable in five seconds:

> **If the rating is outside 1310–1455 every time you look, for three weeks
> straight, it is worth a fresh batch. Otherwise ignore it.**
>
> **Override:** a single reading below **1250** or above **1520** is worth
> flagging immediately, without waiting out the three weeks.

**1310–1455 is a monthly-mean band and must not be read instantaneously.**
Point-in-time rating swings far wider. Over the plateau (2025-07-01 →
2026-08-19, 2,110 games) it ranged **1262 to 1508** and sat outside the band on
**10.7% of games** — so a random glance at the profile has a better than 1-in-10
chance of showing "out of band" with nothing having changed. The band is fine;
the persistence requirement is what makes it usable.

Why three weeks, calibrated on that same known-flat stretch — 33 separate
excursions outside the band, of which:

| excursion | days | games | direction | extreme |
|---|---|---|---|---|
| 2026-02-04 → 02-14 | 9 | 48 | high | 1508 |
| 2026-05-16 → 05-25 | 8 | 36 | low | 1262 |
| 2026-05-05 → 05-10 | 5 | 23 | low | 1272 |
| all 30 others | ≤ 1 | | | |

Nothing stayed out for 10 days. A **14-day** rule would have produced zero
false alarms across the whole plateau; **21 days** is the recommendation because
it gives better than 2× margin over the worst observed excursion, and because
spot-checking is weaker evidence than the continuous game-by-game series these
numbers come from — an excursion can dip back inside the band between two
glances and never be seen.

So **check weekly, not twice.** Three or four looks spread across the three
weeks, all outside the band, all on the same side. The cadence supports it:
5.1 games/day, play on 75% of days, and the longest no-play gap in 13 months
was 6 days — so "it has been out for three weeks" can never just mean "I did
not play." Three weeks is ~110 games.

The override thresholds are set outside everything 2,110 plateau games
produced (min 1262, max 1508). A reading past them is unprecedented rather
than merely unusual, so there is nothing to wait for.

The largest excursion in that table — 2026-02-04 → 02-14, peaking at 1508 — has
since been tested directly rather than assumed, and is noise: no move-quality
metric moved. See "The Jan/Feb 2026 rating peak was a random walk". If trigger 2
ever does fire, run `ratingexcursion.py` on the existing corpus before
annotating anything new; it is minutes of work and may settle the question
without a new block.

Reproduce the calibration from the committed blocks — Q3 2025 onward, own Elo
per game, runs of consecutive games outside the band measured in calendar days.
Re-derive it if the band is ever revised; the 21 days is a property of this
band and this rate of play, not a constant.

The marginal value of another same-era block is now genuinely low. Flatness
holds at p = 0.86 across six Lichess blocks, and the beginner-era blocks supply
the positive control showing the measure moves when skill does. A seventh
settled block would add a seventh null.

**The natural next batch** is the rest of 2026: the corpus ends 2026-08-19, and
Sep–Dec at current volume is ~760 games, so closing out the calendar year some
time in Jan 2027 would produce a properly-sized block on a clean boundary. That
is the default plan unless trigger 2 or 3 fires first.


1. **Find the latest timestamp in the corpus.**

   ```bash
   gunzip -c chess/data/jamorgan_blitz_2026_analyzed.pgn.gz \
     | grep -E '^\[UTC(Date|Time) ' | tail -2
   ```

   Convert that UTC timestamp to epoch milliseconds for the next step.

2. **Download new games** from the Lichess API:

   ```
   https://lichess.org/api/games/user/jamorgan?since=<epoch_ms>&perfType=blitz&rated=true&clocks=true&evals=true&opening=true&sort=dateAsc
   ```

   Lichess's `since` filter can include the boundary game, so the last game
   already in the corpus will often come down again. That's expected — step 4
   dedupes it by GameId.

3. **Annotate** at depth 12, overwriting any server evals that came with it:

   ```bash
   python3 chess/scripts/annotate.py new.pgn new_annotated.pgn --depth 12
   ```

4. **Merge.** Earlier files win on GameId collisions, so put the freshly
   annotated games *first* and the existing corpus second:

   ```bash
   python3 chess/scripts/merge.py corpus_v2.pgn new_annotated.pgn corpus.pgn
   ```

   `merge.py` prints the game count, duplicate count, and date range — check
   these before continuing.

5. **Re-gzip and push.**

   ```bash
   gzip -9 -c corpus_v2.pgn > chess/data/jamorgan_blitz_2026_analyzed.pgn.gz
   ```

### Stockfish in a fresh sandbox

`annotate.py` looks for the engine at `/home/claude/sf/x/usr/games/stockfish`,
overridable via the `STOCKFISH_PATH` environment variable. To install it where
there's no package manager access:

```bash
cd /home/claude && mkdir -p sf/x && cd sf
apt-get download stockfish && dpkg-deb -x stockfish*.deb x
```

Annotation is the slow step — it's a full depth-12 search per ply, parallelised
across cores by `--workers`. A few hundred new games is minutes, not seconds.

### Use `annot_inc.py` for anything over ~100 games

`annotate.py` holds all output in memory and writes once at the end, so a run
killed partway through loses everything. Sandboxes have a per-command time limit
and background jobs do **not** survive between commands — `nohup` does not help.
Two full annotation runs were lost this way before the wrapper existed.

```bash
python3 chess/scripts/annot_inc.py in.pgn out.pgn 240   # 240s budget, then exits
```

It annotates one game at a time, appends and `fsync`s after each, and resumes by
GameId — so re-run it until it prints `DONE n/n`.

It splits input with `annotate.split_games`, **not** on `'\n\n\n'`. Files here
are inconsistent about blank lines between games: the analyzed slices use two,
the canonical 2026 corpus uses one. A `'\n\n\n'` split returns the entire corpus
as a *single* block with no error — it then fails to parse as one game and
annotates nothing. It also exits with a clear message on a game with no
`GameId`, since resuming is impossible without one, rather than raising an
`AttributeError` from deep inside a lambda. Same depth-12 engine call and
same output format as `annotate.py` (it imports `fmt_eval`/`ENGINE`/`CLK_RE`
from it), so the two are interchangeable in the corpus.

Measured throughput, single core: **~2.9 s/game, ~24 plies/s.** That's ~120
games per 240s call. Budget accordingly — a full calendar year of this corpus is
hours.

### Don't commit `__pycache__`

Importing `hanging.py` or `annotate.py` from a sibling script writes `.pyc`
files into `chess/scripts/__pycache__/`. These are *untracked*, so a
`git checkout` before pushing does not remove them and they get swept into the
commit. `chess/.gitignore` now covers this; if bytecode still appears in
`git status`, remove it rather than committing it.

### When GitHub Pages won't deploy

Symptom (hit Aug 2026): `actions/deploy-pages` polls forever printing an empty
`Current status:`, and re-running the workflow just produces another failure.
The Pages API tells the real story where the Actions log doesn't:

```python
GET /repos/justinmorg/justinmorg.github.io/pages          # -> "status": "errored"
GET /repos/justinmorg/justinmorg.github.io/pages/builds   # -> per-build status + duration
```

**Duration 0 with a bare "Page build failed" means the build never started** —
infrastructure, not content. A real Jekyll or content error takes seconds and
names a file, and this repo has `.nojekyll` at root anyway, so files are copied
verbatim and there is nothing for a build to choke on. Six consecutive builds
failed this way while the page itself was fine.

The wedge is bound to the **commit SHA**, not the repo: every failure was
against the same two SHAs, whose deployment records were stuck from the moment
the first one queued. Retrying either kept hitting the same dead record.

Fix, cheapest first:

```bash
git commit --allow-empty -m "chore: fresh Pages deployment record" && git push
```

A new SHA gets a clean record. That worked immediately — 20s build, status back
to `built`. Only if it doesn't: toggle Settings → Pages source off and back
(this repo is `build_type: legacy`, branch `main`, root), or wait out GitHub's
24-hour auto-cancel of stuck queued runs. **Don't keep pressing re-run** — each
retry adds another run to the same jammed queue.

Note that Pages publishes the *current state of the branch*, not a replay of
each commit, so one successful deployment ships every commit behind it. Stale
`queued` runs left in the Actions tab afterwards are inert.

## Hanging-material extraction

`hanging.py` finds the largest single source of thrown-away wins: middlegame
moves played while already winning, with material hanging.

```bash
python3 chess/scripts/hanging.py corpus.pgn light   # -> /home/claude/hits_light.json
python3 chess/scripts/build_drills2.py              # -> chess-drills/index.html
```

`build_drills2.py` takes `hits_light.json` and the page path as optional
arguments, both defaulting relative to its own location in the repo, so it runs
from any clone directory. It applies the 0.02 floor itself. Verified: running it
against a freshly regenerated `hits_light.json` reproduces the committed
`index.html` byte for byte.

Selection, for `jamorgan`'s moves only:

- middlegame — `fullmove > 12` and non-pawn material `> 14` on the **light**
  scale (N/B=1, R=2, Q=4, so 24 at the start). The 3/3/5/9 scale is *not* the
  right reading of that threshold: 14 there would admit R+N vs R+N endings.
- eval before the move `>= +150cp` from jamorgan's POV
- the opponent has a capture with SEE `>= +150`, either already available
  (`missed their threat`) or created by the move (`hung it myself`)

Two things that are easy to get wrong and are handled explicitly:

- **Recaptures are netted.** After a capture, the opponent's recapture scores a
  big raw SEE even for a dead-even trade. For the square the move captured on,
  the whole swap is scored by `see(before, move)` instead. Without this the hit
  count roughly triples and self-inflicted hangs are massively overcounted.
- **The null-move threat probe runs even when in check.** A piece can hang
  *and* the king be attacked; skipping the probe there silently relabels every
  such position as self-inflicted.

### Rerunning this in a fresh sandbox

- **`python-chess` is not preinstalled:** `pip install chess --break-system-packages`
  (1.11.2 as used here). Separate from the Stockfish install below — `hanging.py`
  needs no engine at all, only the PGN's existing evals.
- **`attackers_mask(color, square, occupied)` is public and takes an occupancy
  bitboard.** There is no `_attackers_mask`. SEE needs the occupancy argument to
  see through x-rays; without it, batteries score wrong.
- **Unit-test SEE before trusting a run.** `test_see.py`-style hand-built FENs
  are the likeliest thing to be wrong, not the algorithm — check which squares a
  pawn actually defends before calling a mismatch a bug.
- **Apply the 0.02 win%-error floor for drill sets.** 129 of the 368 hits cost
  essentially nothing: SEE finds material, the eval doesn't move, because there
  was compensation (a bigger capture elsewhere, a check, a counter-threat). They
  meet the criteria but the correct answer in them is "ignore it," which is the
  opposite of the reflex the drills train.

### Don't chase the older "264" figure

An earlier session reported 264 such moves (217 missed / 47 self-inflicted) on a
1,431-game corpus. That number is not reproducible from this pipeline and its
script wasn't kept. The current pipeline gives **368** on 1,515 games (290/78),
of which **239** clear the 0.02 floor (184/55). The 79/21 split is close enough
to the old 82/18 to suggest the same phenomenon, but treat the current numbers
as canonical and don't tune filters to hit the old one.

Counts are baked into `chess-drills/index.html` (drill totals, game count, the
localStorage total). Regenerate with `build_drills2.py` rather than
hand-editing.

### Tick keys, and why `build_drills.py` must not be run

Progress lives in `localStorage` under `drills.done.v1`, one key per drill.

- Endgame drills are `1`…`21`. Unchanged since the page was created.
- Priority drills are `{mode}-{gid}-{ply}` — e.g. `A-xTjfTJRD-26`. **Stable
  ids**, derived from the game and the move, so reordering, refiltering or
  re-splitting the set leaves ticks attached to the right positions.

They were originally positional (`P1`…`Pn`), which meant any rebuild silently
shifted what each tick referred to. That changeover orphaned the existing `P`
ticks once — they're inert entries in the stored object now, harmless but
never matched. There should be no second reset.

The counter denominator is `260` = 239 priority + 21 endgame, set in
`build_drills2.py`'s output and in the reset confirmation string.

`build_drills.py` built the *first* version of the priority set (single P
group, positional keys, no on-page boards) by string-patching a pre-priority
`index.html`. Against the current page most of its anchors no longer exist and
would no-op, but the `id="gC"` section anchor still matches, so it would paste
a second complete priority block in with the old keys — ~500 cards, duplicate
element ids, counter still reading 260, and no error. It now hard-exits if the
page already contains `id="gP"`. It's kept for reference only; `build_drills2.py`
replaces the whole P block rather than mutating what's there, and is safe to run
repeatedly.

### Why this survives the depth-12 caveat

Selection is pure SEE — static move arithmetic, independent of search depth.
Only the win-probability ranking uses evals, and the Lichess logistic saturates
exactly where depth 12 is unreliable: 200cp of error is worth 17.6 win% points
at 0.00 but only 3.6 at +7.0. Re-ranking with every eval clamped to ±5 leaves
the top 50 **98% unchanged** and the full ordered set identical. So the +5
noise the caveat warns about does not move this finding.

### Label audit: the 0.02 floor was letting through ~10% false positives

Found 2026-09-03 by Justin, playing card 8 (`F-DrQ8aRNG-43`). The card marked
21.bxc7 as hanging material and marked "safe" wrong. It is not: **bxc7 is
Stockfish's top move at depth 12 and depth 18**, taking White from about +4.6
to +4.8. The c7 pawn attacks the queen on d8 and promotes, so Bxf3 winning the
queen is answered by cxd8=Q winning it back with a piece over. Justin's
reasoning ("it threatens the black queen even though my queen is threatened")
was correct and the drill was wrong.

**Mechanism.** The H label ANDs a SEE probe (opponent capture >= 150) with a
drop in the stored eval. SEE looks at *one square*; it cannot see a bigger
counter-threat elsewhere. The C label exists for exactly that case and rests
entirely on the eval, so any depth-12 wobble bigger than the floor converts a
compensated move into "you hung a piece". Here the corpus carries +1.12 ->
+0.77 (`wp_error` 0.031, just over the 0.02 floor) where fresh Stockfish gives
+4.65 -> +4.75 at both depths. This is *not* the corrupt-eval failure
documented above — both numbers are ordinary shallow-search misjudgment of a
tactical position, exactly what the depth-12 caveat predicts. The earlier audit
looked for gross single-position corruption and so could not have caught this.

**Rate, measured on all 407 SEE≥150 steps in the F card set at depth 18**
(`verify_labels.py`):

| band | H steps | not a loss at depth 18 |
|---|---|---|
| corpus `wp_error` ≤ 0.05 | 70 | 29 (41.4%) |
| corpus `wp_error` > 0.10 | 212 | 1 (0.5%) |
| **all H steps** | **345** | **36 (10.4%)** |

In 15 of the 36 the played move was the engine's own first choice. Of 62 C
steps, 1 goes the other way and does lose material. On the **239 group P hit
plies specifically, 21 (8.8%) are not errors**, 8 of them the engine's top
move.

The bottom band is roughly 40% junk and the top band is sound — the failure is
concentrated exactly where it should be, since 2 win-percentage points is
inside depth-12's own noise.

**Fixes applied 2026-09-03:**

1. **Floor 0.02 → 0.05** in `build_drills2.py` and `build_forward.py`. Takes H
   false positives from 10.4% to 2.5% while keeping 80% of the volume (hits
   239 → 196). Group P is now 196 cards, and the tick-counter total is derived
   from the page on each build rather than hardcoded at 260 — now 217.
2. **Depth-18 verification for drill labels.** `verify_labels.py` writes
   `chess/data/depth18_verify.json` (committed, ~280 entries, keyed
   `FEN|uci`); `build_forward.py` prefers those evals over depth-12 when
   labelling. 16 group F cards were cleared outright — their anchor was never
   an error — leaving 243 cards / 1,409 decisions / 256 H. Post-build check:
   **zero** label/depth-18 disagreements remain, no decoy contains an H, and
   every hit card still contains one.
3. Not re-annotating the corpus. The floor change is free and uniform;
   per-position verification is only affordable on hit sets.

**What this changes.** The published hanging-material rate is inflated by
something on the order of 5–10% of its own value — the ~4.6% figure is nearer
4.2–4.4% under the new floor. That is a **level shift applying to every block
roughly equally**, so block-to-block comparisons — the shuffle tests, the era
comparison, the pre-registered outcome — survive it. No published finding is
retracted; absolute rate statements should carry the caveat. Note `winprob`
clamps at ±1000, so a drop from +16 to +7 is correctly not a "loss"; that
convention is unchanged and intended.

### Scope: what "hanging material" does and does not cover — settled, do not re-litigate

Raised by Justin 2026-09-03 after noticing a move labelled safe that dropped a
pawn. Three separate questions, measured before deciding, across all **5,529
eligible winning-middlegame moves** in the 2026 block (`gap.py`, sample
classified at depth 18 by playing the engine's PV out and comparing own
material balance at both ends):

| bucket | moves | share losing ≥150 by force |
|---|---|---|
| SEE ≥150 available (the current rule, `wp_error` > 0.05) | 196 | — (this *is* the caught set) |
| pawn-only capture available, `wp_error` > 0.05 | 303 | 25% (30/120 sampled) |
| no capture available, `wp_error` > 0.10 | 761 | 22% (33/150 sampled) |

Three findings:

1. **Two-move tactics are not detected at all.** `threat_after` iterates
   `after.legal_moves` and `continue`s on anything that is not a capture, so a
   fork, skewer or discovered attack that begins with a quiet move is
   invisible. About a third of the forced losses in the "no capture" bucket
   start with a non-capture — `Qb5+`, `Nf7+`, `Rh2`. Roughly 60 instances in
   this block.
2. **The rule catches about half the forced material losses.** ~170 of the 761
   missed moves (95% CI roughly 115–220) lose a piece or more by force. Against
   196 caught, the metric sees something like half of the real total.
3. **"A pawn is capturable" is not a usable rule either.** Three-quarters of
   that bucket loses nothing real — the pawn is defended, poisoned, or given up
   for compensation. Lowering the threshold to 100 adds mostly noise.

The principle that would cover all of it is *material lost by force that a scan
of the resulting position would reveal*, implementable as a shallow forced
material-balance test rather than a static SEE probe. It excludes positional
drift automatically, since drift does not move the material count (78% of the
"no capture" bucket loses nothing and is correctly excluded today).

**Decision (Justin, 2026-09-03): keep the narrow scope.** Immediate loss of a
piece or more only. Reasons: redefining the primary outcome means recomputing
the baseline across seven blocks and restarting the treatment block, and this
would have been the second scope change in two days. The failure mode being
avoided is not a bad change but an endless series of good ones that never
accumulates a block.

So the metric is knowingly a **lower bound on forced material loss, covering
roughly half of it**, and the drill trains the immediate-capture case only.
That is a scope limit, not a bias: it applies to every block equally, so
block-to-block comparison is unaffected. State it as a lower bound in any
absolute claim. The forced-material-loss version is the obvious next metric —
build it *after* this block resolves, never during.

Consequence for the drill wording: the ask now reads "can they win a piece or
more, right now?" and says explicitly that a loose pawn does not count and
neither does a tactic needing a quiet move first. 139 of 1,089 safe steps (13%)
have a pawn capturable, and on those the verdict names it — "Rxe4 wins a pawn,
which is below this drill's threshold". Without that, a correct chess instinct
gets marked wrong once every eight cards, which is the fastest way to stop
trusting the tool.

### Scan level: how much of hanging material needs counting

Added 2026-10-16. `scanlevel.py`. Justin's framing: a safety scan has levels —
seeing what pieces attack, spotting a value mismatch, and counting attackers
against defenders (including recapture order). The question was how much of
the hanging-material damage each level would catch.

Each hit's decisive capture (the opponent's best SEE capture after the move,
as `hanging.py` picks it) is classified in the position after the move, first
match wins:

- **EXCH** — the capture lands on the square I just captured on: an exchange I
  started that nets a loss.
- **L1** — the target has no direct defender.
- **L2** — defended, but the capturing piece is cheaper (SEE values, N = B).
- **L3** — defended and the capturer is not cheaper: only counting finds it.

```bash
python3 chess/scripts/scanlevel.py games 2024H2=h2.pgn Q1-2025=q1.pgn \
  Q2-2025=q2.pgn Q3-2025=q3.pgn Q4-2025=q4.pgn 2026=corpus.pgn
python3 chess/scripts/scanlevel.py cards          # group F, reads chess-drills/index.html
```

Games scope: the six settled Lichess blocks (4,695 games), 180+2 / 300+0,
`hanging.py`'s +150 eval gate, `wp_error > 0.05` (the pre-registered floor),
depth-12 evals. Run `hanging.py` on the 2026 corpus first — 368 (290/78) is
the tripwire. Nothing in the treatment block is touched; this is a baseline
description, not an outcome, and changes no card or protocol step.

| | n | L1 sight | L2 value | L3 count | EXCH |
|---|---|---|---|---|---|
| all games, pooled | 597 | 48% | 26% | 16% | 10% |
| — missed their threat | 432 | 49% | 31% | 15% | 6% |
| — hung it myself | 165 | 47% | 15% | 17% | 22% |
| F cards, all H steps | 256 | 45% | 27% | 20% | 8% |
| F cards, anchors only | 183 | 48% | 25% | 17% | 10% |

- **Three in four hangs need no counting.** L1 + L2 = 74%. L1 share is 39–53%
  in every block (Q4 2025 low at n = 28).
- **Counting cases are not the expensive ones.** Mean `wp_error` 0.38 / 0.30 /
  0.40 / 0.36 for L1 / L2 / L3 / EXCH.
- **EXCH is a self-inflicted mechanism** — 22% of self-inflicted hits against
  6% of missed threats.
- **The F card set matches the games**, so group F rehearses the real mix
  rather than over-weighting the counting cases. Expected: F hits are drawn
  from the 2026 block, which itself matches the pool.
- 116 of 597 targets were the queen; 47 of those undefended.

**F practice feedback by level (2026-10-16 archive — not an outcome).** Post-
reset decisions only, current card keys, decisions over 60s dropped as
distraction (8 of 451, rule set before looking), medians:

| | n | caught | median time | right / wrong |
|---|---|---|---|---|
| L1 | 35 | 69% | 11.1s | 11.2 / 10.0 |
| L2 | 20 | 70% | 9.9s | 9.7 / 13.9 |
| L3 | 16 | 62% | 10.5s | 8.4 / 18.5 |
| EXCH | 7 | 86% | 21.8s | — |
| S (safe) | 347 | 99% | 8.3s | |
| C (compensation) | 18 | 44% | 16.4s | |

No level separates on catch rate; at these n only a ~30-point gap would show.
Three of the 24 misses are known false H labels from "Known mislabels" (card
33 decision 5, L2; card 34 decisions 3–4, both L1), each answered "safe",
correctly. Dropping them: 54/75 caught (72%), L1 24/33 (73%), L2 14/19 (74%).
Card 78 (EXCH) is a real miss and stays. Misses are where false H labels
concentrate — a correct "safe" on a false H is scored as a miss — so the
unaudited remainder likely holds more; the post-block depth-18 pass over wrong
answers is what measures it.
The robust feature is the asymmetry: 5 false alarms in 347 safe steps against
24 misses in 78 hangs — the threshold sits heavily on "safe". Suggestive only
(11 and 6 misses): L1 misses are fast, L3 misses slow, i.e. L1 failures look
like not seeing, L3 like counting wrong. Card misses also include
visualizing the named-not-shown move, which games do not require in the same
way.

**Blind spot — the fourth level is not measured.** A nominal defender that is
pinned or overloaded is counted as a real defender by SEE, so those hangs are
mostly never flagged at all (3 of 597 hits have a pinned defender). That is
the instrument, not evidence of rarity. Forks and quiet-first tactics are out
of scope for the same reason (see "Scope" above). Depth-12 labels at the 0.05
floor carry ~10% false positives (see "Label audit"); no reason to expect that
to differ by level, but it was not checked.

Use: categories for the post-block analysis template, and the case for a
two-speed blitz scan (L1/L2 always, count only when both come up empty).
Not a reason to change anything inside the current block.

### Group F: play-forward, and why the P scan trains the wrong half

Added Sep 2026. `build_forward.py`. The argument, assembled from results already
in this file rather than from anything new:

- Group P shows a position and says, in effect, "something is wrong here, find
  it." That is a *pre-flagged* task.
- The pre-flagged task is the one he is already good at. In matched controls
  where the best move was a capture or check he played it 87% of the time
  (`forcingtest.py`); in the R notes, when a card forced a look, the look
  usually found the answer before the spoiler ("I would only find it by knowing
  something was there").
- The failure in games is the unflagged case: a considered quiet move (median
  8s) in a position with nothing obviously hanging, where the scan never runs
  on the position the move *creates* (H2, 57% of hot-zone drops) or never
  re-runs on a threat that was already there (standing threats +6.28 pp worse
  than fresh ones, `oppmove.py`).
- The think-time section already noted that the 15-second-scan format trains
  the ≤2s slice, which is 10% of floored hits.

So years of puzzles not moving the rate is what this model predicts, not
evidence against it: a puzzle is the flagged task. Group F is built to
reproduce the mechanism instead:

- Each card is a **window of consecutive own moves actually played**, replayed
  one at a time with the opponent's replies. At each step: choose your move in
  your head; the move you played is **named, not shown** (the board stays on
  the pre-move position — Justin's change, 2026-09-03, so the safety call is
  made on a visualized position, as at the board); answer *safe* or
  *something hangs*; the move then appears with the verdict.
- Windows start **3–5 own moves before a floored group P hit** and run **0–2
  own moves past it**, both seeded from the game id, so where the error sits
  inside the card is not knowable. A threat that appears mid-window and is not
  handled is stale by the time it costs material — the standing-threat
  mechanism, reproduced rather than described.
- **60 of the 243 cards are decoys**: windows of 4–7 eligible winning-middlegame
  moves from games where nothing hangs at any step and no move costs more than
  0.10 win-probability. If "safe" is never the right answer, the card is doing
  the scanning.
- Every step carries a ground truth from `hanging.py`'s own SEE probes: **H**
  (SEE ≥150 after the move and `wp_error` > 0.05 — the group P definition
  without the +150 eval gate), **C** (SEE finds material, eval does not move —
  compensation; correct answer *safe*, and the verdict says why), **S** (nothing
  hangs; if the engine disliked the move anyway the verdict says that is a
  different error). **Labels come from `chess/data/depth18_verify.json` where an
  entry exists**, not from the depth-12 corpus evals — see "Label audit" above;
  without that, ~10% of H labels are wrong. After verification the set is 243
  cards / 1,409 decisions, split 256 H / 64 C / 1,089 S, so the base rate of
  "hangs" is ~18%.

A collapsed **"Cards you have done"** block sits under the stage: one row per
finished card, most recent first — date, a tick/cross per decision (hover gives
the label and the answer given), the tally, `decoy` where applicable, and a
link to the game on Lichess. Keys left over from an earlier version of the card
set are counted and named rather than silently dropped, so a rebuild does not
make progress appear to vanish.

Progress is `localStorage` `drills.forward.v1`, keyed `F-{gid}-{ply}` (hit
windows) or `F-{gid}-{ply}-d` (decoys). F cards carry no `class="drill"` and no
tick box, so the 217-drill counter and reset button never touch them — the group R
precedent. Per answered decision the page stores the answer, whether it was
right, the label and milliseconds taken; **Copy my F results as JSON** exports
it, and the earliest `ts` in that export is the intervention start date used
by the pre-registration below.

```bash
python3 chess/scripts/hanging.py corpus.pgn light                 # -> hits_light.json
python3 chess/scripts/build_forward.py corpus.pgn hits_light.json  # -> chess-drills/index.html
python3 chess/scripts/verify_labels.py                             # -> depth18_verify.json
```

Run build and verify alternately until the card count stops changing (usually
two passes): labels decide which cards exist, so a new card can need a new
cache entry. The cache accumulates and is never trimmed to the current card
set — trimming it makes the two oscillate.

The build **hard-exits unless replaying every card's moves from its first FEN
with python-chess reproduces every stored intermediate position**; the page
replays the same UCI moves on a plain 64-square array with its own
castling/en-passant/promotion handling, and that JS was cross-checked against
python-chess on all 1,747 positions of the pre-audit set before commit. Running the script twice is
byte-identical, and `build_drills2.py` / `build_reflect.py` leave the F block
untouched (verified in all directions). The page is ~626 KB, most of it the
embedded card data.

**Backups of the F export.** `localStorage` lives in one browser and the
pre-registration's start date is read from it, so exports are archived in
`chess/data/f_results/f_results_YYYY-MM-DD.json`, roughly weekly:

```bash
python3 chess/scripts/fbackup.py export.json 2026-10-16
```

It refuses to write unless the new export is a superset of the latest
archived one (same answer and timestamp for every decision already on file),
so a cleared or reset browser shows up the day it happens. Archiving is not an
interim look — the card results were never the outcome. The page has no
import, so an archive restores the record, not the browser; adding an import
is a page change and waits until the block closes.

First archive (2026-10-16): 84 cards, 482 decisions, earliest `ts`
2026-09-02 04:00 UTC (2026-09-01 local). Four of the 84 keys are cards dropped
by the 2026-09-03 label audit, answered before the reset start — consistent
with the amendment, and excluded from any analysis of the F results.

**The in-page hit rate is not an outcome.** It will rise with familiarity
whether or not anything transfers, and the cards are the tail of the
distribution. It is practice feedback. The outcome is below.

### Known mislabels found during the frozen block — do not fix until it ends

Cards are **not** edited while the treatment block runs (see "Scope frozen"
below). Wrong labels found in play are recorded here and fixed in the next
card set.

**Card 33, `F-QMTTIZzN-36`, decision 5 — 18...Ne4. Labelled H; should be
safe.** Found 2026-09-27 by Justin. The H label rests on 19.fxe4 (SEE 300),
but fxe4 opens the h5–e2 diagonal and 19...Bxe2 wins White's queen (Black
+5.95 at depth 22). White's real best is 19.Nxe4 dxe4 20.Qxe4 — a knight trade
that nets one pawn. The move did cost something (depth 24: best Nd7/Bf7 ~+3.97,
after Ne4 +3.11, so ~0.9 of a pawn), but it is a loose pawn, below the drill's
piece threshold. Decisions 1–4 (S) are correct.

**This is a new failure class, distinct from the 2026-09-03 label audit.**
That audit caught *wrong evals* — depth-12 wobble turning a compensated move
into a drop. Here the eval is *right*: the drop is real and survives depth 18
and 24. What is wrong is the *explanation* attached to it. SEE finds a
capture on one square, the eval finds a drop, and the label ANDs them — but
the capture is refuted elsewhere (a counter-capture of a bigger piece) and the
drop comes from something else entirely (a pawn lost to a different line).
`verify_labels.py` cannot catch this, because it only re-checks whether the
eval dropped. Its depth-18 entry for this step (`fb` 401 / `fa` 279) does show
the drop; the drop is just not the knight.

**Card 34, `F-fhmnBsNB-56`, decisions 3 and 4 — 27...Rc2 and 28...Rxc3.
Both labelled H; both should be C (safe).** Found 2026-09-29 by Justin. All
three of decisions 2–4 have the same exposed bishop on g5, attacked by the
Ne4, and in all three Nxg5 is answered by a rook taking White's queen or
winning the queen trade. Decision 2 (26...Rxc1) is correctly C. At depth 22,
Nxg5 gains White nothing in any of them: after 27...Rc2 28.Nxg5 Rxd2 Black is
+5.6; after 28...Rxc3 29.Nxg5 h6 Black is +5.8, about the same as the quiet
29.Nxc3. What 3 and 4 have that 2 does not is a **better move passed up** —
27...dxe4 (the Ne4 was en prise to the d5 pawn, +6.4) and 28...Rxd2 (+7.2).
The eval drop is the missed win; the labeller attributed it to the bishop
because a SEE≥150 capture existed. Decision 2 escaped only because Rxc1 was
the engine's top move, so there was no drop to misattribute.

This is the same failure class as card 33, and it shows the mechanism more
cleanly: **the H rule is "a capture ≥150 exists" AND "the move was worse than
best", and nothing ties the two together.** So "safe" in practice silently
also meant "best or near-best" whenever something was capturable.

Both are also floor-marginal. Depth 18 (the cache) gives win-prob drops of
0.055 and 0.055; depth 22 gives 0.025 and 0.048 — under the 0.05 floor, so at
depth 22 neither would be flagged at all. Decision 4 is the card's anchor
(ply 56), so the whole card was built around a false hit, and that ply counts
in the 2026 block's hanging-material numerator.

Fix for the next card set, not this one: for an H label, **play the flagged
SEE capture and evaluate the resulting position at depth 18**; label H only if
the capture actually leaves the opponent up ≥150 cp of material by force.
Otherwise C (refuted capture) or S with the pawn note.

Consequence for the outcome metric: `hanging.py` uses the same one-square
probe, so this class also inflates the primary hanging-material count. Like
the floor issue, it should apply to every block about equally, so block
comparisons survive; its rate is unmeasured. Measure it when the next card set
is built, not before the treatment block is tested.

**Card 78, `F-jr7L9DkN-36`, decision 5 — 18...Qxd3+. Labelled H; the label
is correct, the diagnosis is not.** Raised by Justin 2026-10-14. Not a
mislabel: unlike cards 33/34, the material loss is real and is the one the
label names. Black is ~+6.9 and White's Bb7 is free; best is 18...Rxb7. Played
was 18...Qxd3+ 19.Qxd3 Nxd3 20.Kxd3 Rxb7 — pawn + queen + bishop for queen +
knight, i.e. a knight for a pawn worse than just taking. Depth 22: +6.85 →
+4.74 (win prob ~0.93 → ~0.85), so it clears the 0.05 floor at any depth
checked. The likely miss is the king recapturing on d3.

The point is the **error class**: this is not "a piece left en prise that a
scan would find", it is **a self-initiated exchange that comes out short** —
a counting failure on a sequence the player chose, often with a recapturer
(here the king) not counted. `hanging.py` books it as `hung it myself`
because recapture netting scores the swap on the moved-to square with
`see(before, move)`, which is correct arithmetic; it just puts a different
cognitive failure under the same name.

Rate, measured 2026-10-14 (mechanical split: played move is a capture AND the
flagged opponent capture lands on the same square):

| set | missed their threat | hung it myself (other) | losing trade on own capture square |
|---|---|---|---|
| 2026 corpus, floored hits (`wp_error` > 0.05, n = 196) | 137 (70%) | 40 (20%) | **19 (10%)** |
| F card set, H steps (n = 256) | — | — | **20 (8%)** |

(The F split uses `std`, which is not the same field as the corpus label, so
only the trade column is comparable.) About a third of the corpus's
`hung it myself` hits are this shape; none of `missed their threat` is.

**10% is a ceiling, not the rate of deliberate-trade miscounts.** The split
also catches grabs of a defended unit (e.g. card 95, Nxf7 Kxf7), which are
closer to classic hanging — the defender was missed, not miscounted.

Consequences: none for the frozen block — same rule every block, so the
pre-registered comparison is unaffected, and nothing changes mid-block. For
the next card set: consider splitting this out as its own label (losing
trade) and adding exchange-counting cards, weighted to sequences where a king
or distant piece recaptures. That trains a different skill from the scan, and
the current wording ("can they win a piece or more, right now?") gets the
right answer on these for the wrong reason.

**Card 112, `F-QMTTIZzN-46`, decision 5 — 23...f1=Q. Labelled H (Rhxf1,
"wins 9 pawns"); should be S with the pawn note.** Raised by Justin
2026-10-23. The "piece" is the freshly promoted queen: either rook takes it,
24...Rxf1+ 25.Rxf1 trades rooks, and the real cost is the f2 pawn. The drop
is real (cache depth 18: 525 → 368; depth 20: best 23...Be8 +5.20,
f1=Q +3.53) but it is the passer cashed in early, not material hung. The
verdict's "already on the board (hxg6)" names a different threat — the g6
bishop, attacked by h5 — and that is not live after f1=Q: 24.hxg6 Qf6 is
about +6.5 for Black at depth 20, which is why White traded on f1. Same
family as cards 33/34 (a ≥150 SEE capture and an eval drop ANDed with
nothing tying them together), with a promotion-specific twist: SEE values a
just-promoted queen at 900 though it cost the mover one pawn. Fix for the
next card set: net a promotion's capture as pawn value (or apply the
depth-18 capture-and-evaluate check proposed under card 34, which would
also catch this). Applies equally to `hanging.py`'s count, so block
comparisons are unaffected.

**Card 130, `F-Orh0hlzK-35`, decision 5 — 18.Qf3. Labelled H (dxc3,
"wins 2.0 pawns", "already on the board"); should be S with the
engine-disliked note.** Raised by Justin 2026-11-03. Black's d4 pawn is
effectively pinned: Qd8 sits behind it facing White's Rd1, so 18...dxc3
19.Rxd8+ Rxd8 20.bxc3 leaves White about +2.4 (depth 24). The threat was not
live before the move either. At decision 4 (17.Nc3) the same capture is
correctly labelled C, and 17...dxc3 18.Rxd8+ gives +3.2. The "stale threat"
attribution in the verdict is therefore also false. The drop is real but
positional: best is 18.f4, which harasses the e5 rook while Black's king is in
the centre (+2.09). After 18.Qf3 the eval is +0.51 (both depth 24), about 1.6
pawns of lost initiative with no material loose. Same family as cards 33/34/112:
a ≥150 SEE capture on one square ANDed with an eval drop, and nothing ties the
two together. Here SEE counts only the exchange on c3 and misses the line the
capture opens. Decision 5 is the card's anchor (ply 35), so the card was built
around a false hit, and that ply counts in the 2026 block's hanging-material
numerator. The depth-18 capture-and-evaluate check proposed under card 34
would catch this (after dxc3, Rxd8+ is the engine's reply). As with the
others, it applies equally across blocks.

**Card 153, `F-Nx6N7VgX-54`, decision 5 — 27...Nxh1. Labelled H (Bxf8,
SEE 200); should be S with the engine-disliked note.** Raised by Justin
2026-11-21. At decision 4, 26.Bh6 attacks the Rf8 and 26...Ng3 (the engine's
best, +1.56 at depth 22) forks Qf1 and Rh1, so Bxf8 is refuted by Nxf1 —
correctly labelled C. White then blundered with 27.Qg1, allowing 27...Ne2+,
a king-and-queen fork (+5.34 at depth 22; cache depth 18 `fb` 527). Played was
27...Nxh1 28.Qxh1, about +1.68 — the same edge as decision 4's line under
White's best defence (27.Qf3 Nxh1 28.Qxh1, +1.73). Nothing hangs after
Nxh1: 28.Bxf8 is answered by Qxf4+ and Black is +5.21 (depth 22), so White's
real best is Qxh1. The whole drop (cache `fa` 166, wp 0.226) is the missed
Ne2+. Same family as cards 33/34/112/130, and closest to card 34: a ≥150
SEE capture on one square ANDed with an eval drop that comes from a better
move passed up, with nothing tying the two together. Decision 5 is the card's
anchor (ply 54), so the card was built around a false hit, and that ply
counts in the 2026 block's hanging-material numerator. The depth-18
capture-and-evaluate check proposed under card 34 would catch this. As with
the others, it applies equally across blocks.

**Card 158, `F-gydhyXwc-40`, decision 4 — 20...Qxb4. Labelled H (cxb4,
"wins 7 pawns"); the label is correct, the diagnosis is not.** Raised by
Justin 2026-11-21. The named capture is refuted: 21.cxb4 Rxc2 wins the queen
back and leaves Black +3.07 (depth 22). The real loss is 21.Qxg6: the queen
takes the pawn-defended Ng6 *and* leaves the c-file, so Rxc2 is no longer
available and cxb4 becomes a live threat. Black cannot recapture on g6
(cxb4 takes the queen), and best is 21...Rxc3, a knight for two pawns down —
+1.79 before the move, −0.95 after (depth 22; cache depth 18 `fb` 179 /
`fa` −114). The drop is real and the move does cost a piece, so H stands;
the verdict names the wrong capture. White did not find it (21.Bd4??, when
21...Qxd4 22.cxd4 Rxc2 wins the queen, +6.23). Same error class as card 78
(correct label, wrong explanation), reached here through a different gap:
SEE on b4 counts only the exchange on that square and misses the c-file
counter (Rxc2), while Qxg6 itself has negative SEE, so the probe cannot see
the capture that actually wins. A two-purpose capture (take a defended unit
and unmask a threat by another piece) is outside what a one-square probe can
attribute. The depth-18 capture-and-evaluate check proposed under card 34
would reject cxb4 and fall back to C/S, so this card would then need the
engine PV (Qxg6) to keep its H — worth handling explicitly in the next card
set rather than letting the fix silently downgrade a real hang.

**Card 187, `F-vvoJl3Ii-45`, decision 5 — 24.Nxb6. Labelled C; should not
be "safe" — the Ng4 genuinely hangs and is taken next move.** Raised by
Justin 2026-11-24. The loss happens at decision 4, 23.Qb6 (labelled H, cap
Bxg4, SEE 300, "already on the board (Rxd4)"). The Qd4 was the Ng4's only
defender along the 4th rank; Qb6 forces 23...Qxb6 24.Nxb6 and then ...Bxg4
wins the knight. Depth 22: best 23.Qe5 (+5.83; the trade lands on e5 and
the g4 knight recaptures out of danger), after Qb6 +3.23, consistent with the
corpus `cb` 543 / `ca` 308. So decision 4's H is **correct, but its verdict
is wrong twice**: 23...Bxg4 immediately is refuted by 24.Qxa5 (+7.61), and
the "already on the board" capture it names (Rxd4) is the rook attack that
forced the queen to move, not a stale threat. Same class as cards 78/158
(right label, wrong explanation). 24.Nxb6 is forced and best (+3.40), so
`cb` 296 / `ca` 304 shows no drop, and the C rule (SEE ≥150 AND no eval drop)
calls it compensation. There is none: the material was already lost on the
previous move.

**This is a new failure class, the mirror of cards 33/34/112/130/153.**
Those are false H; this is a false C. The C rule cannot tell "the capture is
answered" from "the capture was already paid for one decision earlier", so
any forced continuation after an H step that leaves the same capture
standing is labelled safe, and the C verdict text ("a bigger capture, a
check, or a counter-threat") is then plainly false. Answering *hangs*, which
is the right scan result, is marked wrong.

Mechanical screen, 2026-11-24, not engine-verified: 22 of the 64 C steps
directly follow an H step, and in **16 cards (14 distinct positions)** the C
step names the same capture as the H before it: 42, 55, 73, 76, 82, 128,
140, 142, 155, 164, 187, 191, 207, 211, 220, 224 (76/207 and 128/140 are
overlapping windows of the same games). These are candidates, an upper bound;
some will be real compensation. Only 187 has been checked.

Consequences: none for the frozen block or the outcome metric — C steps are
not hits in `hanging.py`'s count, and the cards are not edited mid-block.
Fix for the next card set: when a C step's capture is the one flagged H on
the previous decision (same target square), label it **already lost** —
*hangs* scores right, and the verdict says the piece went on the previous
move. Engine-check the 15 other candidates in the post-block review.

**Plan (Justin, 2026-09-27): after the block closes, re-check at depth 18+
every decision marked wrong in the `drills.forward.v1` export**, in both
directions — H answered safe (possible false H, as here) and S answered
hangs (possible missed hang). This is review for learning plus a cheap audit;
it touches nothing in the treatment block. Blind spot, noted so it is not
mistaken for a full audit: a mislabel the answer *agreed with* is never
flagged by this pass.

## Pre-registration: does group F move the hanging-material rate?

Written 2026-09-01, before any F session and before any new block was
annotated. This is the first intervention this project has tried, and the
corpus has three retracted findings from post-hoc reads of small blocks, so
the rule is fixed here and not revisited after the data arrives.

**Intervention.** Group F sessions, run ahead of the P scans. Dose is Justin's
to set and must be written on the line below *before* the treatment block
begins; any change to the F protocol or the card set mid-block restarts the
block.

> Dose (set by Justin, 2026-09-01, before the first session): **at least five
> sessions a week, at least three cards a session.** That is ~15 cards a week,
> so the 299-card set takes ~20 weeks — about the same time the treatment
> block needs to reach 900 games.

**Start.** The intervention starts at the earliest `ts` in the exported
`drills.forward.v1`. The treatment block is every rated Lichess 3+2/5+0 game
with `UTCDate`/`UTCTime` after that timestamp. Everything before it —
including the 220-game pending batch (2026-08-19 → 08-31), which predates
the drill entirely — is pre-intervention and may be folded into the baseline
or left out; it may not be counted as treatment.

**Block size.** The treatment block is annotated and tested once, when it
has reached **≥900 games** (~3,000 eligible moves), the threshold under "When
it is worth pulling a fresh batch". 900 is a floor, not a target: the block is
*whatever has accumulated when the test is run*, provided it is over 900, and
a later, larger block is a sharper test, not a deviation. Decided 2026-09-02,
before any treatment game was annotated — at the August pace (~17 games/day)
900 arrives in late October, well before the 299-card set is finished, and
the plan is to let the block run past that rather than test at the floor.
**No interim look at the outcome metric.**
Interim looks are how the June 2025 dip nearly became a finding. If the
rating triggers fire earlier, `ratingexcursion.py` may be run on the existing
corpus, but the hanging-material rate on the partial treatment block is not
computed.

**Primary outcome.** Floored hanging-material rate per eligible
winning-middlegame move (`hanging.py` denominator, **0.05 floor** — amended
2026-09-03, see "Label audit"; the baseline is recomputed at the same floor so
both sides of the comparison use one rule), corpus-default
scope (3+2 and 5+0, as `features.py` produces it), Lichess only. Baseline is
the six settled Lichess blocks (2024 H2 through 2026) at the same scope,
computed by `blockstats.py shuffle` at test time rather than quoted from a
3+2-only table. Format is not a confound: both formats sit with their era, not
their format (see "Complete 3+2 / 5+0 coverage").

**Decision rule.** `blockstats.py shuffle` with the treatment block added as a
seventh block, `--metric hang`, seed 23, 20,000 draws. Conclude "F moved the
rate" only if the treatment block is the **minimum** block and the
minimum-block p is **< 0.05**. The direction is pre-declared, so this is a
one-sided test on the one block that was singled out in advance; the spread p
is reported alongside but does not decide. A treatment block that is not the
minimum is a null regardless of its p.

**Resolution, stated now so the null means something.** The pooled settled
rate is ~4.6% on the 3+2-only table over 12,952 eligible moves (the
pooled-scope figure is computed at test time and will sit slightly lower, as
2026's 4.33% against 4.73% shows). Against that baseline a 3,000-move
block detects a drop of about **1.1 pp** (4.6% → 3.5%, a cut of roughly a
quarter) at 80% power. A 1,500-move block would detect ~1.4 pp (→ 3.2%). A
real effect smaller than that is invisible to this design, and the honest
reading of a null is "no transfer of the size the drill claims to target," not
"no transfer."

**Secondary outcomes — flags, not decisions.** Reported with the primary, no
decision rides on them, and each needs the seven-block `features.py` run
extended to the treatment block:

1. `hung it myself` rate, same test (`--metric hungself`). F targets both
   halves of group P equally; if only one moves, that is worth knowing.
2. The standing-threat failure rate — blunder rate on the `see_standing >= 150,
   opp_created_threat == 0` arm, standardized as in `oppmove.py` — against
   the published 17.74%. This is the stale-threat mechanism F is built around.
3. H2 share among permanent hot-zone first drops (`forcingtest.py`), against
   the published 57%. Underpowered on one block; logged only.

**Scope frozen 2026-09-03.** The definition of the outcome, the card set and
the F protocol are now fixed for the duration of this block. Anything found
after this date — including bugs and including scope gaps as real as the
two-move-tactic gap above — gets written down and waits for the next block.
Three changes landed on 2026-09-03 (visualization step, label audit, piece-
threshold wording); that is the complete list, and the count is the point.

**Amendments, and why this is not a restart (2026-09-03).** Three changes landed
after the dose was set: the judgment step now names the played move without
showing it (Justin's change — the safety call is made on a visualized position,
as at the board), the outcome floor moved 0.02 → 0.05, and the ask was reworded
to state the piece threshold. All three are legitimate
amendments rather than a broken pre-registration, for one reason: **no outcome
data existed or was inspected.** The treatment block had two days of
unannotated games, nothing was computed on them, and the floor change was
forced by a bug Justin found in a card, not by looking at results. The
integrity condition is that the rule is fixed before the data is seen, and it
was.

What is reset, to keep it clean: **the intervention start moves to 2026-09-03**,
the date the card set and protocol reached their current form — that is, the
first session run against the current cards and the current wording. Cost is
two days of games. The 16 cleared cards and ~40 corrected verdicts mean sessions before
that date were partly drilling on wrong labels, so they are not treatment
either. Everything else stands — dose, decision rule, block size, the
no-interim-look rule.

The rule going forward is stricter now that the block is real: **any further
change to the card set, the F protocol, or the outcome definition restarts the
block, bug fixes included.** If a card looks wrong, check it against a live
engine and say so — that is how this one was caught — but the fix lands in the
*next* block once the current one has started accumulating.

**Odometer.** The F section of the drill page reads `perfs.blitz.games` from
the public Lichess user API (`/api/user/jamorgan`, CORS-open) and shows
`(count − 5,964) / 900`. 5,964 is the API's rated-blitz count on 2026-09-02;
with the start reset to 2026-09-03 the bar now runs slightly ahead, which is
acceptable for a progress display — the block is defined by timestamps, not by
this count. (The profile page had been read as 5,862, off by 102 for reasons
not chased.) The count includes every blitz control, so it tracks the block
only while the games being played are 3+2 / 5+0. The page deliberately fetches and shows no
rating. Constants live at the top of `build_forward.py`.

**Pace line (added 2026-10-12).** Under the odometer, the page shows cards
done against the dose: `floor(days since 2026-09-03 × 15 / 7)`, counted from
local midnight on the intervention start, with "ahead / behind / on pace".
"Cards done" is the same count as the stats line. Display only — it changes
no card, no protocol step and no outcome, so it is not a mid-block change
under the rule above. Constants `DOSE_START` and `DOSE_PER_WEEK` in
`build_forward.py`.

**Test timing fixed at the floor (Justin, 2026-10-30).** Decided before any
treatment game was downloaded, annotated or looked at, so this is an amendment
on the same footing as 2026-09-03, not a broken pre-registration. It replaces
the 2026-09-02 plan to let the block run past 900 toward the end of the card
set (~mid-January at the dose). Reason: Justin wants to move to new practice
methods in November, and expects a null either way.

- **Block end** = the later of (a) the 900th treatment game — rated Lichess
  3+2/5+0, timestamps after the 2026-09-03 start — and (b) his last F session.
  The test runs once, on everything up to that point, under the decision rule
  above unchanged.
- **No new practice method starts before the block end.** Games played under
  a second intervention would contaminate this one. The odometer runs about a
  day's games ahead of the block (it counts from 2026-09-02, and all blitz
  controls), so treat **~915 on the bar** as the safe reading, and confirm
  the 900 by timestamp when the games are pulled.
- **Dose may be front-loaded.** The dose is a floor ("at least"), so doing
  more cards per session is not a protocol change. Justin is aiming for
  ~80% of the set (194 of 243; the "299" above predates the 2026-09-03 audit) by the block end; the page's pace line was
  changed the same day to show cards/day needed for that (display only —
  `PACE_TARGET_SHARE`, `PACE_GAMES_PER_DAY` in `build_forward.py`).
- **What this costs.** Resolution is unchanged from above (~3,000 eligible
  moves detects ~1.1 pp). What changes is the dose: cumulative cards done
  rise across the block, and ~640 of the 900 games (everything before
  2026-10-30) were played with roughly half the set or less done. A null
  therefore reads "no effect of ~1.1 pp or more at a partial dose averaged
  over the block" — weaker than the full-set null the original timing would
  have given. State it that way when reporting.
- State at the decision: Lichess `perfs.blitz.games` 6,603 (odometer 639);
  recent pace ~16 games/day, so 900 lands mid-November.

**Ending the block, in plain terms (clarification 2026-11-24, note only).**
This restates the rule above and changes nothing in it: no card, protocol
step, outcome or decision rule.

1. **The card count is not a requirement for the test.** There's no minimum
   number of cards. 194 (80% of 243) was the aim, and it was reached on
   2026-11-24 (archive `f_results` 2026-11-24). Card count only changes how
   a null is worded: "at the dose actually taken," stated with the final
   count.
2. **What is required: keep to the dose until the end.** At least five
   sessions a week, at least three cards a session, right up to the block
   end. Doing more cards per session is fine.
3. **The end is when both are done.** The block ends when the 900th
   qualifying game (rated Lichess 3+2/5+0 after 2026-09-03 00:00 CT) has
   been played *and* the last F session is done. Games played while card
   sessions continue are still treatment, so stopping the card sessions is
   what closes the block.
4. **Where the end is on the bar: about 901, not 915.** A timestamp pull on
   2026-11-23 found 839 rated blitz games since 2026-09-03 00:00 CT (652 at
   3+2, 186 at 5+0, one 3+0). That makes **838 qualifying** (837 if counted
   from the first card session, 02:49 CT), against an odometer reading of
   838. No blitz was played on 2026-09-02 after the base count, so the
   day-ahead overcount described above never happened. The bar matches the
   block to within a game, provided only 3+2/5+0 is played; any other blitz
   control moves the bar but not the block.
5. **The routine:** keep doing card sessions as usual. On the day the bar
   reaches ~901, do that day's card session, then stop. That is the block
   end. Start nothing new before it. Then pull the games, confirm ≥900 by
   timestamp, and run the test once.

**Block closed: 2026-11-24 23:28:25 CT** (recorded the same night, before any
treatment game was annotated or any outcome was computed).

- **End** = the last F session, finished 23:28:25 CT (first step 23:27:57).
  The last game of the night (`hpSbZ50D`, 3+2) started 23:19:55 and was
  resigned 23:27:38 CT, before that session, so it is in the block. Both
  conditions under "Block end" hold.
- **Games**: **903** rated Lichess 3+2/5+0 games from 2026-09-03 00:00 CT to
  the block end (902 if counted from the first card session at 02:49 CT). The
  first note of this entry said 902 because the Lichess user export had not yet
  listed `hpSbZ50D`, which finished seconds before the query. Corrected from
  the by-ID download the same night, still before annotation. One 3+0 game
  (2026-10-15) is excluded as out of scope. The analyzed block is the
  midnight-start set, matching the intervention-start date convention above.
- **Dose taken**: 196 of 243 cards (81%), 1,133 decisions, archived at
  `chess/data/f_results/f_results_2026-11-24-final.json`.
- **From here**: the test runs once, under the decision rule above,
  unchanged. Games after 23:28:25 CT are post-block.

**Result (run once, 2026-11-25): null. F did not measurably move the rate.**

Tripwire first: the six settled blocks at the 0.05 floor reproduce the
published table exactly (same rates, spread 0.91 pp, p = 0.7921).

Treatment block: 903 games annotated at depth 12 (60,763 evaluated plies),
`blockstats.py shuffle --metric hang --floor 0.05 --seed 23 --n 20000
--tc 180+2,300+0`, treatment added as the seventh block (`TREAT`):

| block | games | eligible | hang, 0.05 |
|---|---|---|---|
| 2024 H2 | 651 | 2,090 | 4.45% |
| Q1 2025 | 375 | 1,228 | 4.15% |
| Q2 2025 | 1,559 | 5,005 | 3.66% |
| Q3 2025 | 363 | 1,300 | 3.54% |
| Q4 2025 | 232 | 693 | 4.04% |
| 2026 (to Aug 19) | 1,511 | 5,517 | 3.55% |
| **Treatment (Sep 3 – Nov 24)** | **903** | **2,537** | **3.63%** |

- **Decision rule: not met.** The treatment block is not the minimum block
  (Q3 is 3.54%), so it is a null whatever its p. Spread 0.91 pp,
  p = 0.84; the minimum block is Q3, p = 0.98.
- **Size.** The pooled baseline is 3.77% (15,833 eligible moves), so the
  treatment block reads −0.14 pp, 95% CI about [−0.94, +0.66] (normal
  approximation, not game-clustered, so slightly narrow). The block had 2,537
  eligible moves, not the ~3,000 assumed, so the detectable drop at 80% power
  was about **1.0 pp** (a quarter of the rate), not 1.1 pp.
- **Wording, as pre-specified:** no effect of about 1 pp or more on the
  hanging-material rate, at the dose actually taken (196 of 243 cards by the
  end, about half the set or less for most of the block). This is not
  evidence that there was no effect at all.

Secondary flags (no decision rides on them):

1. `hungself`, same test: treatment 1.18% against 0.89–1.30% in the other
   blocks; spread p = 0.89. Null.
2. Standing-threat failure rate (`fblock_standing.py`, `see_standing >= 150`,
   `opp_created_threat == 0`, standardized on oppmove.py's strata). Tripwire:
   six-block standing arm = **17.74%**, matching the published figure.
   Treatment raw 15.97% (n = 382) against 16.77% (n = 2,600); standardized on
   the shared strata 16.81% against 15.76%, +1.05 pp, one-sided game-level
   permutation p = 0.67. Null, and the sign flips under standardization.
3. H2 share among permanent hot-zone first drops (`forcingtest.py`): not run.
   It needs fresh engine searches, it was declared underpowered on one block,
   and it was logged only.

**What this means for the plan.** As the "If it is null" paragraph below
says, the next step is practice at the board, not more cards. Do not re-cut
this block looking for a subgroup where F worked; that is the June-dip
mistake. The annotated treatment block is in the repo as
`chess/data/jamorgan_blitz_2026_fblock_analyzed.pgn.gz`, not merged into the
2026 corpus file, so the settled blocks stay as published.

**Exploratory comparison after the test (2026-11-25), not pre-registered.**
Asked for by Justin after the null, to see whether *anything* moved. The 11
measures were fixed before running (`fblock_explore.py`): treatment against
the six settled blocks pooled, game-level label permutation, 5,000 draws,
seed 23, two-sided. The bar is **p < 0.005** (Bonferroni over 11).

| measure | treatment | six blocks | 2026 block | p |
|---|---|---|---|---|
| reached ≥ +200 in middlegame (`reached` bucket) | **46.7%** | 52.2% | 53.9% | **0.003** |
| blunder rate, moves 13+ | 8.74% | 9.46% | 8.58% | 0.014 |
| blunder rate, level positions (±100) | 8.47% | 9.82% | 10.25% | 0.023 |
| avg s/move, moves 1–25, 3+2 | 5.78 | 5.95 | 6.01 | 0.014 |
| share of 3+2 moves with ≤ 15s left | 5.74% | 6.98% | 7.89% | 0.073 |
| blunder rate, move 26+, not lost | 10.09% | 10.78% | 9.49% | 0.23 |
| score when ever ≥ +300 | 68.6% | 67.3% | 68.3% | 0.61 |
| score in level endgames | 44.9% | 43.5% | 43.3% | 0.76 |
| lost on time / won on time | 3.3% / 8.2% | 3.1% / 8.1% | 4.8% / 7.9% | 0.83 / 0.90 |
| score − Elo-expected | −0.14 pts/100 | +0.24 | +0.34 | 0.83 |

Only `reached` clears the bar. The difference holds within each time control
(3+2: 46.4% vs 51.7%; 5+0: 47.8% vs 54.8%). The games that did not reach a
winning position went to `even` and `losing`, not `lost`. By month: Sep
45.6%, Oct 47.1%, Nov 47.1%, against 50–61% in every 2026 month before. **Read it the way Q4 2025's 43.5% is read**:
an untested flag, not a finding, and not evidence about F. It was not
pre-specified, `reached` has dipped like this once before with no
explanation, and the block's average rating was higher (1,404 against 1,374
for 2026 and 1,351 pooled), so opponents were stronger. Rating within the
block was flat: about 1,450 over the first five games, about 1,440 over the
last five, score − expected ≈ 0.

**What is not an outcome.** Rating (150 points of movement with no change in
play is the calibration). Score rate (matchmaking holds it at 50%). The
in-page F hit rate or false-alarm rate. Any metric first examined after the
block was annotated — the Q4 2025 `reached` cell is the record of what
happens otherwise.

**If it is null.** The conclusion is that rehearsal on cards does not install
the trigger at the size the test can see. The next thing to try is *at-board*
practice — a run of games at a slower control with the single instruction to
run the H2 check on every move — not more cards, and not a re-cut of this
block. That would be pre-registered the same way.

**If it is positive.** Replicate on the following block before it enters the
"What two years actually changed" table as an effect; one block is exactly
the shape of the three retracted findings.

## Position-level feature tables

`features.py` makes one pass over the annotated blocks and emits two flat
tables, so questions that used to need a bespoke PGN walk become a groupby.

```bash
python3 chess/scripts/features.py \
  2024H2=h2.pgn Q1-2025=q1.pgn Q2-2025=q2.pgn Q3-2025=q3.pgn 2026=corpus.pgn \
  CC-2024Q4=cc_2024q4_analyzed.pgn CC-2026=cc_2026febapr_analyzed.pgn \
  --tc 180+2,300+0 --user-map CC-2024Q4=justinmorg CC-2026=justinmorg \
  --out /home/claude/features
```

- `moves.csv.gz` — one row per **own** move; opponent moves appear as context
  columns, not rows. 178,684 rows over the seven blocks.
- `games.csv` — one row per game, 5,404 games.
- `manifest.json` — per block: path, resolved user, games read / matched /
  dropped and why, plies, eval coverage, date range, `--tc`, script SHA.

Runtime is ~100 s single-core for the whole set, including SEE probes and
complexity counts on every row. It regenerates faster than it can be
meaningfully version-controlled, so **the tables are not committed**;
`chess/.gitignore` covers `chess/data/features/`. Commit the script and the
manifest, not the CSVs.

Centipawns are player-POV throughout, matching `hanging.py`'s `cp_before_me`.
`mate_flag` marks rows where either endpoint is a `#N` score (±10000) — without
it a delivered mate reads as a ~9,800cp swing and destroys any mean it touches.

Definitions are imported from `hanging.py` and `outcomes.py` rather than
restated, so `elig_P`, peak/trough buckets and endgame-entry buckets agree by
construction. **Import `outcomes.bucket_of` downstream too** — reimplementing it
with `cp >= -100` instead of `-100 < cp` moves four games between `level` and
`losing`, which is enough to make a validation run look broken.

### It reproduces every published figure

Confirmed on the seven-block run: reached 2,865 / 63.9%; endgame entry
1,073 79.4% / 401 53.2% / 774 42.7% / 1,443 19.1%; flag wins 434 of 2,619 =
16.6%; per-block hang rates 5.02 / 5.21 / 4.40 / 4.31 / 5.51 / 4.95%. Anything
that disagrees is a bug in `features.py`, not a new finding.

Two expected differences, both scope rather than error:

- The 2026 hang rate reads **4.33%** here against **4.73%** in the table above,
  because that table is 3+2-only and this run is 3+2 *and* 5+0 — eligible moves
  go 2,640 → 5,517. Most tables in this README are narrower than the standing
  3+2/5+0 default. Check the scope line before comparing.
- Q1 2025 shows 1,228 eligible against 1,224, from a handful of 5+0 games the
  wider filter admits.

### The `block` column parses as an integer, and it corrupts exactly one block

`2026` is a valid integer literal; `2024H2`, `Q1-2025` and the rest are not. So
`pd.read_csv` on `moves.csv.gz` infers the `block` column's dtype **per chunk**
and lands on a mix of `int64` and `object`. A filter written the obvious way:

```python
m[m.block == '2026']        # silently matches only part of the block
```

returns whichever rows happened to be parsed as strings and drops the rest. It
emits a `DtypeWarning` about mixed types and nothing else. Read the column
explicitly:

```python
pd.read_csv(path, dtype={"block": str, "gid": str})
```

Found Aug 2026 while validating the Q4 2025 run: six of seven per-block hang
rates reproduced to the digit and **2026 alone** came back at 4.43% over 1,829
eligible moves instead of 4.33% over 5,517 — a third of the block, missing, in
the one block whose label is numeric. That looked exactly like a real
pipeline bug for about twenty minutes. `gid` has the same hazard (chess.com ids
are `cc`-prefixed and safe, Lichess ids are 8 chars and usually but not always
non-numeric).

Same family as the `CHESS_USER` and `Termination` failures: no error, a
plausible-looking table, and the only signal was that a published figure did
not reproduce. Validate against a known number.

### One row per game, without `groupby().apply()`

Sampling one move per game — needed constantly, since move-level rows are not
independent — fails in the pandas version here:

```python
pool.groupby('gid').apply(lambda d: d.sample(1))     # KeyError: ['gid'] not in index
```

The group key collides with the column of the same name, with or without
`group_keys=False`. Use shuffle-then-dedupe instead; it is also faster:

```python
pool.sample(frac=1, random_state=1).drop_duplicates('gid')
```

`forcingtest.py` builds its control set this way.

### The endgame-entry ply bug
`features.py` initially scoped endgame-entry detection to own moves. It belongs
**outside** the mover branch — `outcomes.py` has it there — because the endgame
is frequently entered by the *opponent's* move. Scoping it to own moves detects
entry one ply late, which shifts ~50 games between eval buckets and moved every
row of the endgame-entry table by 1–1.5 pp: `winning` read 1,123 / 78.3%
against the correct 1,073 / 79.4%.

The failure mode is worth remembering because it is silent and small. Nothing
errors, no count goes to zero, and the resulting table is plausible — the only
signal was that it didn't reproduce a published figure exactly. Same class as
the `CHESS_USER` and `Termination` failures: validate against a known number
before trusting a new pipeline.

### Guardrails

Each hard-exits rather than emitting a plausible-looking table:

1. Games read but none matching the user — the `CHESS_USER` silent zero.
2. Eval coverage below 100% — catches a `_raw` file fed in by mistake.
3. Zero flag games across all blocks — the chess.com free-text `Termination`
   failure, per `outcomes.py`'s precedent.
4. Duplicate `(gid, ply)` keys. A `gid` in more than one block warns rather than
   exits.

### Deliberately not columns

First-major-deterioration ply, phase bands and trajectory typologies are
groupbys on `moves.csv`, not stored fields. Their cutoffs will get argued over,
and baking them in means re-running the pass each time.

## Think time and error rate

The one crossing the corpus had never been run: seconds spent on a move against
whether that move was a blunder. `features.py`'s `spend` column makes it a
groupby. Scope throughout is own moves, `fullmove > 12`, non-mate,
`0 <= spend <= 60` (8 negative and 55 over-60 rows are clock adjustments and
lag, dropped exactly as `clockstate.py` does it).

**Blunder rate rises monotonically with think time, in both formats.**

| spend | 3+2 | 5+0 |
|---|---|---|
| 0 (premove) | 6.13% | 9.09% |
| 0–1s | 7.19% | 6.07% |
| 1–2s | 7.81% | 6.56% |
| 2–4s | 8.78% | 7.98% |
| 4–8s | 10.13% | 9.23% |
| 8–16s | 12.55% | 10.74% |
| 16s+ | 15.69% | 17.36% |

It survives conditioning. Direct standardization across 594 strata — move band
× legal-move quartile × captures available × eval bucket × in-check × format —
puts fast (≤2s) at 7.29% and slow (≥8s) at 12.78%, a +5.50 pp gap against
+5.77 pp raw. The difficulty proxies absorb almost nothing. Stratified
permutation, 2,000 shuffles: p < 0.0005.

### The predicted pattern is absent

The hypothesis worth testing was "fast move with plenty of clock → board vision
or impulse failure." That cell is the *safest* on the board:

| 3+2 | fast (≤2s) | slow (≥8s) |
|---|---|---|
| pressure (<30s) | 10.22% (n=11,653) | 16.92% (n=1,773) |
| moderate | 6.52% (n=9,685) | 13.63% (n=8,721) |
| comfortable (>90s) | 5.56% (n=11,686) | 12.44% (n=13,013) |

Time pressure is real and roughly additive, but it is the smaller of the two
effects. 5+0 shows the same layout.

### It reaches group P

Per eligible winning-middlegame move, floored hang rate by spend: 1.57% (≤1s),
2.96%, 4.01%, 4.31%, 5.35%, **8.18%** (16s+). Median spend on a floored hit is
8.0s against 6.0s across eligible moves. **Only 10% of floored hits occur on
moves of ≤2s.**

Holding the objective situation fixed — the 5,119 eligible positions where
material was *already* hanging before the move, so the task is identical
across rows — the failure rate still climbs:

| spend | failed to address a standing threat |
|---|---|
| ≤2s | 6.8% [5.13, 8.40] (n=917) |
| 2–4s | 10.4% [8.43, 12.32] |
| 4–8s | 11.5% [9.83, 13.33] |
| 8–16s | 13.4% [11.50, 15.31] |
| 16s+ | 21.4% [18.28, 24.37] (n=673) |

Self-inflicted hangs show the same gradient on a smaller base: 0.91% → 2.31%.

### What this does and does not license

**It does not license moving faster.** Think time is a *response* to difficulty,
not an independent input, and difficulty is not measured here — `n_legal` and
capture counts are weak proxies, and even the conditioned set above spans a
loose knight and a piece that cannot cleanly be saved. Reverse causality is the
leading explanation and this design cannot rule it out. Any reading of the form
"spend less time and blunder less" is unsupported and would be acted on at real
cost.

What holds regardless of causality is a **targeting** fact: the error mass sits
in positions that got real time. The plausible reframe is that hard positions
are correctly identified and then failed at two to three times base rate, which
is a resolution problem rather than a scanning one. That is consistent with the
~76% of blunders in won positions that are judgment rather than hanging
material, and it puts a question mark over the 15-second-scan drill protocol —
that format trains the ≤2s slice, which is 10% of the hits.

### The multi-PV test: solution narrowness does not explain it

`multipv.py` annotated the full contrast set — all 3,076 conditioned positions
with a usable clock at ≤2s or ≥8s — at depth 16, `multipv 8`, recording how many
moves come within 100cp of best. Coarse bins: only-move (1) / narrow (2–3) /
wide (4+).

**The selection runs backwards from the confound hypothesis.** Fast moves sit
on positions with *fewer* adequate replies, not more:

| | only move | narrow (2–3) | wide (4+) |
|---|---|---|---|
| fast (≤2s) | 51.0% | 29.7% | 19.3% |
| slow (≥8s) | 31.4% | 33.8% | 34.9% |

Failure to address a standing threat, within difficulty bin:

| difficulty | fast (≤2s) | slow (≥8s) | gap |
|---|---|---|---|
| only move | 6.6% [4.5, 9.0] n=468 | 19.5% [16.4, 22.5] n=677 | +12.9 |
| narrow (2–3) | 7.7% [4.8, 11.0] n=272 | 15.4% [12.8, 18.1] n=729 | +7.6 |
| wide (4+) | 5.6% [2.3, 9.0] n=177 | 12.9% [10.5, 15.4] n=753 | +7.2 |

Standardized across the three bins: fast **6.7%**, slow **16.2%**, gap
**+9.5 pp** — conditioning does not attenuate the raw gap at all.

### The difficulty interaction did not replicate

On the first 1,300 positions the gap ordered monotonically by difficulty
(+12.2 / +9.7 / +4.9 pp), which fits an appealing mechanism: see it and play it
fast, or fail to see it and grind. The only-move-minus-wide contrast was
+7.3 pp at p = 0.052, so the remaining 1,776 positions were annotated to settle
it.

**On the held-out 1,776 alone the interaction is +0.2 pp, p = 0.47.** The
monotone ordering is gone — held-out gaps run +13.1 / +6.9 / +12.9. The
pooled 3,076 figure of +5.6 pp at p = 0.027 is not a valid test, because the
1,300 in which the pattern was spotted are inside it.

Third instance of this failure mode here, after the June 2025 dip and the
Q1→Q3 hanging-material drop. All three: a monotone ordering across small bins,
a mechanism that explains it, and no replication. **Do not re-chase it.** The
honest reading is that the fast/slow gap is roughly constant across solution
narrowness.

The main effect is unaffected — it rests on 3,076 positions and a standardized
+9.5 pp, not on the ordering.

**What this closes and what it doesn't.** The natural confound — that long
thinks select positions where only one move works — is refuted, and refuted in
the wrong direction to rescue it. Solution narrowness does not explain the
think-time gradient.

But `n_within_100` measures how *narrow* a solution is, not how *hard it is to
find*, and here those come apart badly. When material is hanging and exactly one
move holds, that move is frequently forced and obvious — a recapture, the single
escape square — so it is played in two seconds and counted as maximally
difficult. That is the likeliest reading of the 51.2% figure above, and it means
this instrument is measuring something adjacent to what the question needs.

So: one door closed, not all of them. Human difficulty remains unmeasured, and
a design that captured it — reply-move complexity, whether the saving move is a
capture or a quiet retreat, whether the threat is one or two moves deep — would
be a different annotation, not more depth on this one.

The finding stands as a targeting fact and is now harder to explain away. It
still does not license moving faster; see the paragraph above.

### The annotations are committed

`multipv.py` output for all 3,076 conditioned positions is stored at
`chess/data/multipv_standing_threat_d16.jsonl.gz` — depth 16, `multipv 8`,
178 saturated. Unlike the `features.py` tables, which regenerate in 100 s and
are gitignored, this is ~75 minutes of engine time and does not come back
cheaply. Use it rather than re-running:

```bash
gunzip -c chess/data/multipv_standing_threat_d16.jsonl.gz > mpv.jsonl
```

`multipv.py` resumes by `(gid, ply)`, so pointing it at this file as its output
and passing a wider `--keys` extends the set rather than redoing it.

`multipv_first_subsample_seed23.csv` records which 1,300 positions were
analyzed *first*. The held-out replication below depends on that split, and
regenerating it from the seed alone is fragile — it assumes the row order of an
intermediate file. Keep the list.

### Detection depth: does engine search depth separate fast and slow errors?

Pre-specified (`depthlabel_prespec.md`, then `_v2.md`). The multi-PV count
measures narrowness, not difficulty; this tries a different cheap axis — the
shallowest search depth at which the played move is visibly bad. Engine
difficulty, not human difficulty, by construction.

`depthlabel.py` searched all 10,304 think-time-scope blunders (own move,
`fullmove > 12`, non-mate, `0 <= spend <= 60`, `drop_cp >= 200`, seven-block)
at depths 1/2/4/8/12, unrestricted and restricted to the played move,
`ucinewgame` before every search so deeper results cannot leak shallower via
the hash. `loss_d = best_d − played_d`. ~0.14 s/position, 25 min single-core.

**v1 failed its own validity gate.** G1 passed (80.3% confirmed at depth 12,
`loss12 >= 200`; the 2,035 unconfirmed are excluded). G2 — ≥85% of SEE-flagged
blunders should be visible at the 200cp line by depth 2 — came in at **81.2%**
(1,746 / 2,150) and the run stopped as specified. Diagnosis on engine columns
only: two-thirds of the misses *do* show the loss shallow, just short of 200cp
(median `loss2` 123cp — shallow search credits compensation that isn't there);
88 show nothing shallow at all, and spot checks put the SEE flag and the real
refutation at odds there (same family as the group F audit's 10.4% false
positives).

**v2**, written before the primary contrast was computed under any cutoff:
shallow := `loss1 >= 100 or loss2 >= 100`. G2 becomes calibration (93.1%), not
a test — the cutoff was chosen having seen it.

**Result: the prediction fails, and leans the other way.** Shallow share among
confirmed blunders, fast (≤2s) vs slow (≥8s):

| | fast | slow | fast − slow |
|---|---|---|---|
| raw | 65.0% (n 2,100) | 71.7% (n 3,010) | −6.69 pp |
| standardized (50 strata) | | | **−3.06 pp [−6.28, +0.34]**, p = 0.056 |
| S1, `hang_label == none` | 57.7% | 62.8% | −3.34 pp [−7.25, +0.61], p = 0.11 |

Same sign in both seeded halves (−2.40 / −3.63 pp). Not supported; the
reversal is not claimed either (two-sided p 0.056, direction not predicted).
By spend band the shallow share is nearly flat, 59–61% under 1s rising to
70–74% from 4s up.

**What it does say.** 5,719 of 8,269 confirmed blunders (**69%**) lose at
least a pawn to a depth-1–2 search, and that holds across every spend band —
these errors are not a fast-move phenomenon. 3,718 of them carry
`hang_label == none`: the SEE rule behind groups P/F sees roughly 2 in 5 of the
shallow errors (it misses forks, pins, removed defenders). Read with the
think-time and stale-threat findings, the shallow errors look like a
pre-commit check that wasn't run, not a scan that was run too fast.

**What it cannot say.** Shallow-for-the-engine ≠ obvious-to-Justin. The label
is usable as a drill filter only once checked against his own read of the
positions (play-forward cards where the blunder is "painfully obvious" in
hindsight vs. invisible even when told).

Data: `chess/data/depthlabel_d1-12.jsonl.gz`, one line per blunder, keyed
`(gid, ply)`, with `uci`, `best_cp{d}`, `played_cp{d}`, `loss{d}`,
`best_move{d}`. Reproduce:

```bash
python3 chess/scripts/depthlabel_analyze.py /home/claude/features/moves.csv.gz \
  chess/data/depthlabel_d1-12.jsonl.gz --v2
```

Without `--v2` it reproduces the v1 gate failure.

### A resumability trap worth remembering

`fens.csv.gz` is ordered by block, so a budgeted `multipv.py` run left partway
through holds an all-2024-H2 sample. The first 171 positions computed here were
exactly that. Analyzing a partial file would have produced a single-block result
presented as corpus-wide, with nothing visibly wrong with it.

Any resumable runner over a sorted input has this property. Draw a seeded
random subset up front and run *that* to completion, rather than truncating a
sorted queue — the same reasoning as the rarefaction and block-selection
artifacts recorded elsewhere in this README.

## What the opponent's previous move predicts

The raw crosstab said forcing moves are followed by *fewer* blunders than quiet
ones — checks 7.95%, captures 8.46%, quiet 10.16% — which is backwards from the
intuition and was sitting in the open threads as an uncontrolled result.

All three rows are confounded, each in a different way. `oppmove.py` reports the
controlled version:

```bash
python3 chess/scripts/oppmove.py /home/claude/features/moves.csv.gz
```

It hard-exits if the raw crosstab does not reproduce the four published rates,
on the `features.py` precedent — validate against a known number before
trusting a new pipeline.

Scope: own moves, `fullmove > 12`, non-mate, 108,151 rows. Blunder =
`drop_cp >= 200`, at the +2 line and inside the depth-12 reliable band. Method
is the think-time treatment — direct standardization across move band ×
`n_legal` quartile × `n_caps_avail` × eval bucket × `tc`, within-stratum
permutation for p, game-clustered bootstrap for the interval. Row-level
intervals would be too tight; moves inside one game share an opponent, a clock
trajectory and a position.

**`in_check` is not a stratum axis here, unlike the think-time run.** It is
perfectly collinear with the exposure for the check arm — 0 disagreements in
108,151 rows — so including it leaves zero usable strata rather than
controlling anything.

### The capture effect is a recapture effect

| group | n | raw | standardized |
|---|---|---|---|
| quiet | 68,774 | 10.16% | 9.96% |
| capture — recapture | 14,689 | 7.31% | **7.92%** |
| capture — fresh | 12,691 | 9.79% | **10.72%** |
| pawn_break | 2,462 | 10.44% | 10.24% |

- quiet − recapture: **+2.02 pp** [+1.43, +2.66], p < 0.002
- quiet − fresh capture: **−0.80 pp** [−1.44, −0.15], p = 0.024
- pawn_break − quiet: +0.15 pp [−1.39, +2.57], p = 0.91

The pooled capture row was two populations glued together. When the opponent
takes something you can take straight back, the reply is close to automatic and
the blunder rate is genuinely low. When the opponent takes something fresh, the
rate is *above* quiet, not below. Splitting on `opp_prev_was_recapture` — a
column `features.py` already carries — resolves the paradox entirely and
reverses the sign of the part that was interesting.

The surviving pooled contrast (quiet − capture, +1.03 pp [+0.55, +1.50]) is
therefore not worth quoting on its own. It is a weighted average of a large
real effect and a small opposite one.

`pawn_break` is null against quiet and stays null. On 2,462 rows the interval is
four points wide, so this is "not detected," not "not there."

### The check row is not identifiable

Not a null result — an unanswerable one, and worth recording as such rather
than as an effect size.

`in_check` is collinear with the exposure, and `n_legal` barely overlaps:
median 3 legal moves after a check against 31 otherwise. Only 4,002 non-check
rows have `n_legal <= 8` at all, against 9,522 check rows.

Forcing the comparison into that overlap, exact-matched on `n_legal`, gives
check −2.00 pp [−3.70, +0.15], p = 0.13 on 8,464 rows. Directionally safer,
interval covers zero, and the comparison group — non-check positions with under
nine legal moves — is itself unusual enough that a clean read was never
available. **The published 7.95% is measuring the difficulty of picking the
wrong move out of three, not anything about checks.**

### Old threats are the dangerous ones

The raw created-threat row is definitional. `opp_created_threat == 1` implies
`see_standing >= 150` in every one of 19,486 rows — 0 exceptions — so half the
raw comparison is positions where nothing can be hung, which guarantees a low
rate for reasons unrelated to skill.

Re-posed within the material-hanging set, where the arms are comparable, it
**reverses**:

| | n | raw | standardized |
|---|---|---|---|
| threat newly created | 19,486 | 11.58% | 11.46% |
| threat already standing | 3,006 | 16.73% | **17.74%** |

**−6.28 pp [−7.88, −4.70], p < 0.002**, over 4,631 games.

The threat the opponent just created gets handled. The threat that has been
sitting there — that already survived one of your own moves — is the one that
costs material. Fresh danger draws a re-scan; a threat that persists through a
quiet continuation becomes furniture.

This agrees with the think-time section's standing-threat gradient rather than
competing with it, and it sharpens the group P protocol: the reflex to train is
not "look harder after a forcing move," it is "re-check the threats that were
already on the board before this move."

**The selection caveat is load-bearing.** For a threat to be "already
standing," it must have survived a previous own move, so that arm is selected
on having already been missed once. Some unknown share of the 17.74% is that
selection rather than a fact about stale threats. This design cannot separate
them — same shape as the reverse-causality caveat on think time, and it should
be read with the same restraint. What holds regardless is the targeting fact:
the error mass sits on threats that are not new.

### What this closes

Open thread 1 is resolved. Two of its three rows were artifacts of how the
exposure was defined rather than findings about forcing moves, and the third
is a real effect pointing the opposite way from the raw table. The general
lesson is the one the `material.py` benchmark section already records in a
different form: **check what a category guarantees before comparing rates
across it.** `opp_created_threat` guaranteed the outcome was possible;
`capture` guaranteed nothing consistent at all.

## The first major deterioration: level games are decided early

Thread 2, run Aug 2026. The question: in games entered level, is there a
*moment* where the thread is lost — and does it sit in the npm 19–13 band where
`material.py` located the level-position deficit?

```bash
python3 chess/scripts/firstdrop.py /home/claude/features
```

Validation-gated on the features.py precedent: it hard-exits unless the input
is the 5,404-game / 178,684-row run, the published bucket counts reproduce, and
the middlegame-entry buckets below reproduce. Every number in this section
prints from that one command.

### Middlegame entry has a POV trap

Entry eval must be measured **side-aware** — White: `cp_before` of own move 13;
Black: `cp_after` of own move 12. Reading `cp_before` of the first own move
≥ 13 for both colours measures the position *after the opponent's move* when
playing Black, and opponent errors systematically inflate that eval: it moved
~280 games from `level` into `up` before the fix. The side-aware own-move proxy
recovers the phase map's every-ply buckets to within 0.5–2%:
**4,600 games = 1,662 up / 1,930 level / 1,008 down** against the phase map's
4,637 = 1,670 / 1,938 / 1,029 (the 37-game gap is games with no own move at
the entry ply). Same family as the endgame-entry ply bug — one ply of POV
drift is enough to corrupt a bucket table while looking plausible.

### Fate of the first drop decides the game

First drop = first own move with `drop_cp >= 200`, non-mate. Recovered =
`cp_after` back within 50cp of the pre-drop eval within 5 own moves. Level
games, n = 1,930:

| first-drop fate | n | score |
|---|---|---|
| no 200cp drop ever | 305 | 80.3% |
| dropped, recovered | 545 | 58.2% |
| dropped, permanent | 1,080 | 28.8% |

The gradient is partly definitional — losing games contain drops — so do not
quote it as a finding on its own. What is not definitional: **56% of level
games contain a permanent drop, and that share is 55–57% in every one of the
seven blocks**, both chess.com blocks included. Same replication shape as the
hanging-material result. Median timing: **fullmove 16**, IQR 13–22. 59% of
permanent first drops land in **moves 13–25 with npm ≥ 13** — the hot zone —
and that share is 56–60% across every threshold (200/300) and recovery window
(3/5/8) tested.

### The npm 19–13 prediction: half right, wrong lens

The marginal distribution does peak at npm 19–13 (hazard 8.4 per 100 at-risk
moves vs 3.5 at 24–20). But the cross-tab reverses it. First-drop hazard per
100 at-risk own moves, level games:

| npm \ moves | 1–12 | 13–18 | 19–25 | 26+ |
|---|---|---|---|---|
| 24–20 | 1.65 | **9.87** | **12.01** | (n=22) |
| 19–13 | 3.85 | 6.14 | 10.09 | 11.33 |
| 12–8 | — | 5.76 | 7.14 | 7.05 |
| 7–0 | — | — | 7.14 | 5.33 |

**Conditional on move number, hazard is highest at full material and falls
monotonically as pieces come off** — the opposite ordering from the prediction.
The marginal 19–13 peak is composition: that band happens to span the dangerous
moves. So there *is* a moment, and it is the early middlegame — but the
dangerous state is piece-heavy positions at moves 13–25, not a material band.

This also closes the loop on `material.py`. A game still level at an npm 19
crossing is at ~move 15 with the whole hot zone ahead of it; a game still level
at npm 11 has already survived it. The crossing deficit that peaked at npm
19–13 and vanished by 11 was the hot zone seen through a material lens —
selection, not a property of those material levels.

### The mechanism: judgment on considered moves in quiet positions

The 633 permanent hot-zone first drops:

| | hot zone | baseline (all such moves) |
|---|---|---|
| hang_label `none` | **70%** (442) | — |
| material already hanging (SEE ≥ 150) | 29% | 26% |
| opponent had just created a threat | 27% | 22% |
| opponent's previous move quiet | **71%** | — |
| spend, median | **8.0s** | 6.0s |
| played in ≤2s | 13% | — |
| in check | 2% | — |

The move that decides a level game is typically a *considered* move — more
time than baseline, only 13% snap moves — in a quiet, piece-heavy position
with nothing hanging and no fresh threat. A judgment failure after real
thought. That is the think-time targeting fact localised: the error mass was
already known to sit on moves that got real time; now it has an address —
the early middlegame of level games. Standing threats are barely elevated
(29% vs 26%), so this is *not* the group P phenomenon wearing a disguise;
group P's ~24% ceiling is confirmed from yet another direction.

### What it does not say

Where and what kind, not *why*. Distinguishing "bad plan" from "missed a
tactic two moves deep" needs eyes on positions — thread 6's
difficulty-instrument gap, which no groupby closes. Group R below exists to
collect exactly that evidence. And the usual causal caution: spend at the drop
is a response to the position; nothing here licenses moving faster.

### Group R: the reflection set

`build_reflect.py` puts the top 40 of these positions (by win-probability
cost, Lichess blocks only, matching group P's Lichess-only precedent) on the
drill page as **group R** — not a drill but a notebook. Each card shows the
position before the move, the opponent's quiet previous move, the move played
and the time spent, then a free-text box: *why this move — what did you see,
what was the plan, what were you worried about?* The spoiler holds the eval
swing and a depth-16 "what was better" line (deeper than the corpus on
purpose; these ~40 engine lines cache in `features/reflect_engine.json`).

Selection: level at entry, permanent first drop, moves 13–25, npm ≥ 13,
`hang_label == none`, quiet opponent move, not in check — the hot-zone
judgment set, 274 candidates, top 40 taken.

Notes persist in `localStorage` under `drills.reflect.v1`, keyed
`R-{gid}-{ply}` on the stable-id precedent, so rebuilds keep notes attached to
their positions. The **Copy my notes as JSON** button exports every non-empty
note *with its position context* (FEN, move played, evals, spend) — the
intended workflow is to write a batch, export, and read them back in a session
to look for what is systematically seen and missed. Reflection cards carry no
`class="drill"` and no tick checkbox, so the 260-drill counter and the reset
button never touch them; running `build_reflect.py` twice is byte-identical,
and it does not disturb the P/A/B/C/D blocks.

```bash
python3 chess/scripts/firstdrop.py /home/claude/features    # selection input
python3 chess/scripts/build_reflect.py                      # -> chess-drills/index.html
```

### The forcing layer: not what I miss, what I let happen

The first nine group R notes produced a hypothesis, and seven of the nine
contained some version of "I never saw that capture." Tested with
`forcingtest.py`:

```bash
python3 chess/scripts/forcingtest.py /home/claude/features --depth16-check
```

Treatment = the 330 permanent hot-zone judgment drops (both sites). Control =
positions passing the *same* filters from the *same* games where the move
played was fine (`|drop_cp| <= 30`), one per game, n matched. Controls differ
from treatment in the outcome only — not phase, material, opponent-move type
or check state. Two depth-12 searches per position; forcing = capture or
check; permutation on the group label, 10,000 draws.

The hypothesis is ambiguous between two claims, and they come apart:

| depth 12, n = 330 each | blunders | controls | Δ | p |
|---|---|---|---|---|
| **H1** best move in the position is forcing | 28% | 28% | −0.6 pp | 0.93 |
| **H2** best *reply* to the move played is forcing | **57%** | 27% | +29.4 pp | <0.0001 |
| the move actually played was forcing | 18% | 32% | −14.5 pp | <0.0001 |

**H1 is null.** Blunder positions contain no more missed resources than
positions played fine. And in controls where the best move *was* a capture or
check, he played it **87%** of the time, against 48% when the best move was
quiet. Finding his own forcing moves is a strength, not a weakness — the vivid
"I never saw the hanging queen" moments in the R notes occur at base rate and
are a hindsight artefact.

**H2 is large.** The game-deciding move is a *quiet* move that loses to an
*immediate* capture or check. Depth-16 replication on a 60/60 subsample holds
both halves: 23%/33% on H1, 53%/27% on H2.

Caveat, stated because the number invites over-reading: a ≥200cp drop usually
has to cash out as material, so part of H2's 57% is mechanical. The finding is
the **asymmetry**, not the level — own forcing layer handled at 87%, the
opponent's not checked at all. Do not quote the 57% alone.

This unifies three previously separate results, all of which are
opponent-resource blindness and none of which is own-resource blindness:
standing threats reading 6.3 pp more dangerous than fresh ones, group P's
`missed_their_threat` class, and H2. **The unification is descriptive, not a
claim that they are one event** — see "Three failure modes, not one" below,
where they turn out to be close to statistically independent. The training rule
that follows is one-sided and cheap: **move chosen, hand not yet moved — what are their checks
and captures against the position this creates?** That layer accounts for 57%
of these errors. The other 43% get punished quietly and no scan will catch
them; they are what the rest of the R notes are for.

The mechanism, as he described it unprompted in a group R note (game
`vQvOtLkI`, 15...Qg6) before any of this was analysed:

> I am scanning these positions and seeing no immediate threats or one threat,
> so I assume I can just play the move to respond to the one threat or play the
> plan I had in mind already.

That is H2 stated from the inside: the scan runs on the position *as it stands*,
finds nothing or one thing, and never runs again on the position the chosen move
would create. Worth keeping verbatim — it is the clearest statement of the
failure in the project, and it came from the player, not the tables.

Two documented members of the quiet-punishment 43%, for whoever picks this up:
`7k30XvzG` 21...Qb8 and the queen trap after `vQvOtLkI` 15...Qg6 (16.Bc2). Both
are positional and neither is caught by any forcing-move check.

### All 40 group R notes: what the batch says

Completed Aug 2026. The first nine generated the forcing-layer hypothesis; the
remaining 31 were written afterwards and the full batch exported as JSON. What
follows is a **qualitative reading of 40 self-reports**, and it must not be
read as evidence at the level of anything else in this README. Three reasons,
all of which the batch itself demonstrates:

- **n = 40**, selected as the *costliest* hot-zone judgment drops, so it is the
  tail of the distribution, not a sample of it.
- **Hindsight contamination.** Every note was written with the position on
  screen and the spoiler one click away. Several notes visibly change direction
  mid-paragraph once the answer is checked.
- **Introspective salience is not frequency.** Already established the hard way
  in this project; the batch supplies a second demonstration, below.

Use these as a hypothesis source and a description of the phenomenology. Every
claim here needs a matched-control test before it counts.

#### 1. The deficit is the trigger, not the vision

The most consistent thing in the batch: **when the card forces a look, the look
usually works.** Across roughly a dozen notes he correctly predicts the answer
before opening the spoiler — `cA2oTuZe` ("before checking the answer, I now see
the knight fork on c6" — yes), `ODQTL7Lp`, `T1BHxakK`, `bFQvzzSM`, `zrOBgtud`,
`2SVfN1tw`, `SXNKVcS7`. Stated directly in `vQvOtLkI`:

> that's hard for me to see and I would only find it by knowing something was
> there.

This is the most decision-relevant thing in the batch, because it discriminates
between two remedies. If the failure were *capacity* — can't see these patterns
— the answer would be pattern training at volume. If it is *invocation* — the
scan is competent but doesn't fire — the answer is a cheap unconditional
trigger, which is exactly the H2 pre-move check the forcing-layer section
already recommends. The batch leans hard toward invocation.

Caveat that has to travel with it: predicting the answer *given* that a card
says an error occurred here is a far easier task than finding it at the board
under a 3+2 clock with no such guarantee. This is suggestive of invocation, not
proof of it.

#### 2. H2 restated from the inside, repeatedly

The `vQvOtLkI` quote above was one note. The full batch says the same thing in
many voices: "I definitely didn't look at Black's responses" (`1mylWNui`),
"never considered that my opponent could move its bishop and grab my queen"
(`Tjx1Tbg9`), "didn't check on what the response might be" (`ZRgDesop`), "I
just didn't sense any clear danger" (`uq7BvP6Y`).

One sub-pattern is worth naming because it is mechanically specific and easy to
drill: **moves that change the geometry, scanned on the old geometry.** Pawn
moves dominate it — `3eLsCWEU` (17.f3 weakens e3, and he says so: "I didn't see
how I weakened e3 with my move"), `SXNKVcS7` (14.f4 opens Nxe3 forking queen and
rook), `KcwgSovn` (21.g4 and the queen ends up trapped). A committal pawn move
is precisely the case where the position after the move is *least* like the
position scanned, which is a plausible reason this class is over-represented —
but "over-represented" here is 3–5 notes out of 40. **It has now been tested
against the corpus and it is null** — see "Pawn moves are not more dangerous
than piece moves" below.

*Correction.* An earlier revision of this paragraph said `features.py` "already
carries the move played." It does not: `moves.csv.gz` carries `opp_prev_san`,
the *opponent's* previous move, and there is no column for the player's own
SAN. `pawnpiece.py` re-walks the annotated PGNs to recover it and merges on
`(gid, ply)`. The claim was wrong when written and is corrected here rather
than quietly deleted, on the same principle as the retracted-findings section.

#### 3. The H1 illusion is stronger in the full batch, and is still null

**About 12 of the 40 notes — roughly 30% — center on a missed opportunity of
his own** rather than a missed threat: a hanging enemy queen (`3ZLHVBRE`), a
free rook (`7DITZaKI`), a loose piece (`PjDjVZR9`, `cMp7o2xx`), an unplayed
fork (`P6CmgTjR`), a resource never considered (`f7Y2RfNx` "I certainly never
considered Rb4", `x1r5LfF9` "never considered or saw Rxh2", `uq7BvP6Y`,
`wX0eYRY3`, `nx39s6Dw`, `MXQW6nTb`, `cA2oTuZe`).

Two of them explicitly notice the mismatch and say so — `PjDjVZR9` ("this
doesn't seem to fit the others"), `cMp7o2xx` ("again, not a missed threat to me
but a missed opportunity").

**This is the single most important thing in the batch, and it is important as
a warning.** Thirty percent is a large, vivid, self-consistent pattern that the
player independently identified as a distinct category. It is also the exact
claim `forcingtest.py` tested against matched controls and found **null at
p = 0.93** — blunder positions contain no more available captures and checks
than positions from the same games where the move played was fine, and where
the best move *was* forcing he played it 87% of the time.

Nothing here reopens H1. What the batch adds is a measured sense of how
misleading introspection is on this axis: the null hypothesis produced a 30%
subjective hit rate in the tail. Anyone reading these notes fresh will
reconstruct H1 within ten cards. It is on the do-not-re-chase list, and this
section is the reason it will keep looking worth re-chasing.

#### 4. Planlessness precedes the committal quiet move

A recurring setup, roughly 6–8 notes: no candidate appealed, so a default move
got played. "I suspect I scanned the options my pieces had and didn't see
anything compelling so I pushed a pawn" (`cA2oTuZe`); "not sure the plan other
than a vague idea to park a rook on the semi open file" (`7DITZaKI`); "I didn't
have a concrete plan, but thought I could create some kind of problem by
pushing the king around enough" (`2QMMesgU`); "I don't think I had much of a
plan after that" (`wX0eYRY3`).

**This is the best qualitative candidate yet for the positional-decay
residual** — the 32% of hot-zone drops that `pvplayout.py` found never become
material at all, and the 57% positional share above +350cp. It fits the shape:
a considered move (median 8s), quiet, nothing hanging, no forcing punishment,
eval simply stops being his. Two of the notes are from positions he was already
winning, which is where that regime lives.

It is also the hardest thing here to turn into a test, because "had no plan" is
not a column and has no obvious proxy. Do not start by running an engine; this
is the thread 6 design problem wearing different clothes.

#### 5. Four notes where review did not resolve the error

`7k30XvzG` ("even now, I don't see the danger in my move... there's something
I'm missing here"), `2QMMesgU`, `f7Y2RfNx` in part, and `3ZLHVBRE` ("no idea
what I was thinking here"). These are positions where the player had unlimited
time, the answer available, and still could not reconstruct what went wrong.

Worth keeping as a category. A hot-zone drop that survives untimed review by
the person who played it is not a scanning failure under any reading, and these
are the most likely members of the positional bucket. `7k30XvzG` was already
recorded above as a documented member of the quiet-punishment 43%, from the
first nine notes, which is mild independent support for the category.

#### 6. Player-flagged eval errors: three claimed, one real

Three notes dispute the engine: `bdWcvWUA` (13.Bf3), `Ifg6B0mx` ("this looks
like another eval error. Lichess doesn't see this as +6"), and `qwOlV23r` (the
spoiler's reply line). `bdWcvWUA` is the confirmed corrupt eval already
documented under "Individual evals can also just be wrong" — and note it was
found *by reading a group R card*, which is how it entered this README in the
first place. The other two are unverified.

**Do not read this as a 7.5% error rate.** The measured rate of gross eval
corruption is ~0.3% (one position in 330, re-evaluated at depth 12/16/20), and
`Ifg6B0mx` at `cp_before` = 602 sits above the +5 line where depth 12 is known
to be noisy — ordinary depth wobble is the null explanation and it has not been
ruled out. Player disagreement is a useful pointer and a bad estimator. If any
future analysis turns on these specific plies, re-check them against a live
engine first; nothing currently does.

#### 7. One concrete repertoire item

`owWTo8kf` 13.Ne5, met by Nxc6: "this has gotten me before in the London."
That is a named, recurring, fixable line rather than a statistical tendency,
and it belongs with the openings section's "where the book stops" table rather
than with any of the above. It is the only note in the batch that names a
specific opening trap.

#### What the batch does not support

Several notes self-diagnose as moving too fast (`6GWSiBPt`, "this one was just
me moving too fast"), and the batch does contain fast, costly errors. **That
question is closed** — thread 7 pre-specified a decision rule, both tests
failed (T1 non-monotone, T2 null at p = 0.31), and the surviving lean is logged
as a post-hoc flag. The notes are the source of that hypothesis, not evidence
for it, and re-reading them will make it feel true again.

#### Handoff

The exported JSON is the batch as written. The two testable hypotheses it
raises are **pawn moves versus piece moves** (§2, a groupby on existing
columns, needs a pre-specified rule and a held-out check given how many
post-hoc tests this corpus has already absorbed) and **planlessness** (§4, not
currently measurable). Everything else in this section is description.

### Pawn moves are not more dangerous than piece moves

The one testable hypothesis the 40 R notes produced. **Pre-specified in
`chess/scripts/pawnpiece_prespec.md`, written before any output was
inspected.** Result: **null**.

```bash
python3 chess/scripts/pawnpiece.py /home/claude/features7 \
  2024H2=h2.pgn Q1-2025=q1.pgn Q2-2025=q2.pgn Q3-2025=q3.pgn \
  2026=corpus.pgn CC-2024Q4=cc_2024q4_analyzed.pgn \
  CC-2026=cc_2026febapr_analyzed.pgn
```

Scope is the **seven-block** run (5,404 games / 178,684 rows), matching the
`oppmove.py` precedent whose method this copies. Own moves, `fullmove > 12`,
non-mate, 108,151 rows. Blunder = `drop_cp >= 200`.

Four hard gates, all pass: the features run identity; the in-scope row count
of 108,151; **`oppmove.py`'s published raw crosstab reproducing exactly**
(check 7.95%, capture 8.46%, pawn_break 10.44%, quiet 10.16%) from columns this
analysis does not otherwise use; and 100.00% SAN merge coverage.

Castling is excluded as pre-specified — 1,602 rows, 1.48%, blunder rate 6.80%,
notably safer than either arm and structurally unlike both.

| | pawn | piece | diff |
|---|---|---|---|
| raw | 9.44% (n=22,501) | 9.61% (n=84,048) | **−0.17 pp** |
| standardized | **9.94%** | **9.55%** | **+0.40 pp** |

Standardization is across 390 strata — move band × `n_legal` quartile × eval
bucket × `in_check` × `tc` × **own move was a capture** — retaining 99.7% of
rows. Within-stratum permutation, 10,000 draws, seed 23: **p = 0.12**. The
pre-specified rule required p < 0.01. Null.

**The sign flip is the interesting part and is not a finding about pawns.**
Raw, pawn moves look *safer*; standardized, they look marginally worse. That
means pawn moves are selected into easier positions — which is a fact about
when he pushes pawns, not about pawn moves being dangerous. It is the same
lesson as the `material.py` benchmark section and the `opp_created_threat` row:
**check what a category selects for before comparing rates across it.** Without
the controls this would have been published as "pawn moves are safer," which is
equally wrong in the other direction.

What survives is +0.40 pp on a ~9.5% base — under a twentieth of the effect
size, and not distinguishable from zero at this sample size, which is 106,237
rows and not going to get meaningfully bigger.

The exploratory hot-zone cut (moves 13–25, `npm_light >= 13`, 41,896 rows), the
cut with the most overlap with the positions that generated the hypothesis, is
smaller still: raw −0.18 pp, standardized **+0.11 pp**. Labelled exploratory in
the pre-spec and it does not rescue anything.

**Fifth notes-derived hypothesis to test null or reverse**, after H1, the June
2025 dip, the difficulty interaction and thread 7. That base rate was written
into the pre-spec as the prior and is now worth treating as a standing
expectation rather than a repeated surprise: the R notes are an excellent
source of *mechanism description* and a poor source of *frequency claims*. The
one place a note has changed a published finding remains `bdWcvWUA`, where the
player caught a corrupt eval — an observation about a single position, not a
rate.

### Three failure modes, not one

The forcing-layer section groups the standing-threat result, group P and H2
under one description. The obvious next question is whether the description is
hiding a single underlying event — whether the standing-threat finding and the
thread 2 first-deterioration finding are the same thing seen from two angles.

```bash
python3 chess/scripts/firstdrop.py /home/claude/features   # produces the input
python3 chess/scripts/coincide.py  /home/claude/features
```

Validation-gated on the `firstdrop.py` precedent: it hard-exits unless the input
is the 5,404-game / 178,684-row seven-block run and the published event counts —
standing arms 19,486 / 3,006 at 16.73%, 1,930 level-entry games, 633 hot-zone
drops — all reproduce. Every number below prints from that one command.

Events, all defined from columns already in `moves.csv.gz`:

- **A** — permanent hot-zone first drop, in a game level at middlegame entry
  (633 games)
- **B** — standing-threat blunder: own move, `fullmove > 12`, non-mate,
  `see_standing >= 150`, `opp_created_threat == 0`, `drop_cp >= 200` — the
  failed half of the "already standing" arm (503 moves in 420 games)
- **P** — group P floored `missed_their_threat` hit (629 moves in 522 games)

**Answer: they are not the same event, and they are close to independent.**

#### They are almost never the same move

Only **14 of the 633** hot-zone drops (2.2%) are also standing-threat blunders;
28 (4.4%) are group P floored hits. The decomposition shows why, and it is more
informative than the 29%-vs-26% figure the thread 2 section reports:

| of the 633 hot-zone drops | n |
|---|---|
| no material hanging | 451 (71%) |
| hanging, threat the opponent **just created** | 168 |
| hanging, threat **already standing** | **14** |

The hanging-material minority of the hot zone is almost entirely *fresh*
threats — the arm `oppmove.py` found to be the **safe** one. The stale-threat
mechanism is essentially absent from the hot zone. The "barely elevated
(29% vs 26%)" line in thread 2 was right about the conclusion and was averaging
over two arms that point opposite ways.

#### They barely co-occur in the same games

Within the 1,930 level-entry games, exposure-matched on own moves after move 12
(quintiles) so that long games cannot fake co-occurrence, 10,000 within-stratum
permutations, seed 23:

| | both | observed | independence predicts | odds ratio | p |
|---|---|---|---|---|---|
| A × B | 71 | 3.7% | 3.2% | 1.30 [0.95, 1.75] | 0.12 |
| A × P | 63 | 3.3% | 2.9% | 1.19 [0.85, 1.62] | 0.21 |

A slight positive lean, neither significant, both intervals covering 1.0. Two
tests run, both null.

#### The before/after cut is definitional — do not quote it

Of the 86 standing-threat blunders inside the 71 co-occurring games: 72 after
the first drop, 14 at it, **0 before**. That zero is forced — a standing-threat
blunder is by definition a ≥200cp drop, and the first drop is the *first* ≥200cp
drop, so nothing can precede it. Same family as the `opp_created_threat` row
being definitional: check what a category guarantees before comparing across it.
What is informative is that most standing-threat blunders in these games land
*after* the game was already decided.

#### The loss budgets add rather than overlap

| within the 1,930 level-entry games | games | losses | % of 1,016 | score |
|---|---|---|---|---|
| A only | 562 | 397 | 39.1% | 27.4% |
| B only | 115 | 68 | 6.7% | 38.7% |
| **both** | **71** | **54** | **5.3%** | 22.5% |
| A or B | 748 | 519 | 51.1% | 28.7% |
| A or B or P | 827 | 559 | 55.0% | 30.5% |

Corpus-wide over 5,404 games and 2,585 losses: A or B is **26.2%** of all
losses, A or B or P is **32.4%**.

The marginal-effect check is the sharpest evidence they are distinct. In games
with no hot-zone drop, a standing-threat blunder costs 55.8% → 38.7%
(−17.1 pp). In games that already have one, it costs 27.4% → 22.5% (−4.9 pp).
If these were one event, B would add nothing once A had happened. It adds less,
not nothing — the shape of a floor effect in games already lost.

#### What this changes

The opponent-resource-blindness umbrella stays as a *description*; it is not one
mechanism. Three consequences:

1. The H2 pre-move check and the standing-threat re-scan address **different
   games**, so their value adds rather than overlapping. The combined story
   covers ~32% of all losses, which is the number to quote rather than anything
   smaller derived from assumed overlap.
2. The hot zone is not group P wearing a disguise, confirmed a second way — 2.2%
   move-level overlap, and the material that does hang there is fresh, not stale.
3. Anything targeting stale threats will not move the thread 2 flow, and vice
   versa. They are separate training targets.

**Status and caveats.** Not pre-specified — the question came out of a summary
of open items, so read it as exploratory. Two co-occurrence tests were run and
both are null, which is the direction that needs least protection from multiple
comparisons. The standing-threat arm carries its usual selection caveat (a
threat is "standing" only if it survived a previous own move). And "games
containing the event" is an upper bound on attribution, not a causal share —
the 72 post-drop standing-threat blunders are mop-up in games already lost.

### Thread 7: does severity skew fast? No.

Several group R notes observed that some of the *costliest* drops were 1-3s
moves against a hot-zone median of 8s, suggesting severity and frequency run
opposite. Tested with the rule written down first:

```bash
python3 chess/scripts/thread7.py /home/claude/features
```

**Pre-specified decision rule:** mean `wp_error` must decline roughly
monotonically with spend (T1) AND the top `wp_error` decile must over-represent
<=2s moves against the 13% base rate (T2).

| spend | n | mean `wp_error` | 95% CI |
|---|---|---|---|
| <=2s | 83 | 0.302 | [0.274, 0.332] |
| 2-4s | 90 | 0.320 | [0.292, 0.348] |
| 4-8s | 148 | 0.289 | [0.272, 0.306] |
| 8-16s | 190 | 0.271 | [0.257, 0.287] |
| 16s+ | 119 | 0.279 | [0.261, 0.298] |

T1 is not monotone — 2-4s is the peak and 16s+ turns back up. T2 is null: 15.9%
of the top decile at <=2s against a 13.2% base, p = 0.31. **The rule fails.**

A directional lean survives and is worth logging, but only as a flag. Holding
sharpness fixed (`n_legal` tercile x `n_caps_avail` x eval bucket), fast is
+0.041 worse, permutation p = 0.008; median spend in the top decile is 6.0s vs
8.5s, p = 0.016; and the direction holds on all four splits tried (Lichess
+0.045, chess.com +0.019, 2024-25 +0.031, 2026 +0.079). **Both tests are
post-hoc** — added after the point estimates leaned — the fast arm is 83
positions and the chess.com arm is 8. This is the exact shape of the three
findings already retracted here: plausible mechanism, monotone-looking point
estimates, no pre-specification. Not promoted. Even if it later replicates,
the ceiling stands: it would identify a subset worth pausing on, not license
"move slower".

### Clock: the first cut that separates clock from difficulty

The standing caveat is that clock state at any crossing is downstream of the
middlegame that produced it, so nothing licenses moving faster. The way out:
a clock *advantage* has two sources, and they are not equally confounded. Your
own speed is tangled with your position's difficulty. The opponent's pace is
largely their trait.

```bash
python3 chess/scripts/clockdecomp.py /home/claude/features
```

**C1**, at fullmove 25 (3+2, n = 3,377), both axes carry weight: your clock
high-vs-low is +10.4 pp holding theirs fixed, theirs low-vs-high is +13.3 pp
holding yours fixed. Not decisive — pressing an opponent makes them slow, so
their move-25 clock is partly your doing.

**C2** is the real cut. Opponent pace measured over moves 1-12, before
middlegame difficulty diverges, standardized over your own opening pace and
opponent Elo quartile, 3+2 only (n = 4,433):

| opponent's opening pace | n | raw | standardized |
|---|---|---|---|
| slow | 1,491 | 52.6% | **53.6%** |
| mid | 1,521 | 48.3% | 48.2% |
| fast | 1,421 | 45.6% | **45.5%** |

**+8.1 pp, two-sided permutation p = 0.0003.**

**C3** kills the obvious alternative — that fast opponents are simply better
prepared. Eval at move 12 is flat across the three groups (median +19 / +11 /
+13 cp; share worse than -100 running 26.9 / 25.1 / 23.0%). Adding eval@12 to
the stratum set attenuates the contrast only to **+7.0 pp, p = 0.0003**, and it
is largest in the level bucket (51.8% vs 41.7%).

**What this licenses.** For the first time in this corpus, a clock edge shows
value that cannot be attributed to your own position's difficulty, because the
variation is in the opponent's behaviour rather than yours. What it does *not*
license is anything about your own speed: the mirror arm is non-monotone
(44.6 / 51.7 / 51.3 standardized), slow openings being worst for you is exactly
the confounded direction, and the think-time gradient is untouched by this.

Residual threat: opponent opening pace is not randomly assigned and may proxy
playing style rather than clock alone. Real, but far weaker than the objection
that has blocked every previous clock result. A difficulty instrument (thread 6)
would close it properly.

### The quiet-punishment 43%, characterized

H2 covers 57% of the 330 hot-zone judgment drops. The residual was defined only
by what it is not, and no forcing-move check will ever reach it.

```bash
python3 chess/scripts/forcingtest.py /home/claude/features   # prerequisite
python3 chess/scripts/quiet43.py     /home/claude/features
```

n = 143 quiet-punished vs 187 forcing-punished. Almost everything is null —
spend, `fullmove`, `npm_light`, `n_legal`, captures available, king attackers,
material balance, game length, score. One contrast is large and clean:

| | quiet-punished | forcing-punished | p |
|---|---|---|---|
| `cp_before` | **+210** | +116 | 0.0003 |
| `cp_after` | **-131** | -237 | 0.0001 |
| `drop_cp` | 341 | 353 | 0.43 |

Same size of error, different endpoints. The quiet half starts from a position
you had *already made good* and lands somewhere only slightly worse. The forcing
half starts near level and lands clearly lost. So quiet punishment is not a
cheaper error — it is an error made from a better position, and it is the one
where nothing hangs, nothing checks, and the eval simply stops being yours.

Three things that looked like findings and were killed:

- **Opponent Elo +93 in the quiet half.** Entirely chess.com pool calibration.
  Within Lichess: +12, p = 0.18.
- **The quiet half keeps bleeding** (-128 -> -335 vs -246 -> -366 over the next
  five own moves). Tested properly the difference is -35 cp at p = 0.27, and the
  forcing half starts lower so a floor effect is live. Do not quote the
  trajectory numbers.
- **Site difference in quiet share**, Lichess 48% vs chess.com 21%, p = 0.0002.
  Rests almost entirely on CC-2024Q4 (CC-2026 is n = 6), and the date-matched
  Sep-Dec 2024 contrast is +17.9 pp at **p = 0.14**. Logged, not promoted.

**Handoff.** The 143 positions are written worst-first to
`features/quiet43.csv`. The paid half — a depth-16 PV playout splitting *delayed
tactic* from *positional decay* — has since been run; see "Two regimes, split by
how good the position was" below. Answer: mostly positional, and sharply
dependent on the pre-move eval.

**Also note:** `cp_before` and `cp_after` are one fact, not two. `cp_after =
cp_before - drop_cp` exactly (zero residual across all 330 rows), and `drop_cp`
is null between the halves, so the two p-values above are the same finding
counted twice. The claim has one degree of freedom: quiet punishment happens at
a higher pre-move evaluation.

And the two-group split is really a gradient. P(punishment is quiet) by pre-move
eval: 37% at <=0, 36% at 0-150, 42% at 150-350, **63% above +350**. Flat, then a
jump. The 43% headline averages over that. Post-hoc; wants pre-specified
re-testing before it is quoted as a finding rather than a description.

### Two regimes, split by how good the position was

The paid half of the quiet-punishment question. If the punishment is a *delayed
tactic* — material, just arriving on move 3 or 5 instead of move 1 — the remedy
is calculation depth and it folds into the forcing-layer work. If it is
*positional decay* the remedy is a different skill entirely.

```bash
python3 chess/scripts/pvplayout.py /home/claude/features
```

Pre-specified: from the position immediately after the played move, depth 16,
walk the PV up to 10 plies, material balance from my POV read at the END of the
window so a capture-and-recapture nets to zero. Delayed tactic := PV mates
against me OR balance ends >=150cp worse. Controls run identically — without
them "material moved" means nothing, since it moves in ordinary play too.

| | n | delayed tactic | median material change |
|---|---|---|---|
| quiet-punished | 143 | **27.3%** | 0 cp |
| forcing-punished | 187 | 42.8% | -100 cp |
| controls | 330 | 15.8% | 0 cp |

Quiet vs controls **+11.5 pp, permutation p = 0.0054**. Real but small: about
three-quarters of quiet punishment never becomes material at all, and the median
case loses *exactly nothing* over the next ten plies. It just gets worse.

The gradient is the actual finding. Control baseline is flat across the same
bands (15 / 16 / 12 / 19%), so this is not level positions simply being sharper:

| eval before the move | n | delayed tactic | median material change |
|---|---|---|---|
| <=0 | 32 | **62%** | -225 cp |
| 0 to +150 | 37 | 27% | -90 cp |
| +150 to +350 | 30 | 17% | 0 |
| +350 and up | 44 | **9%** | 0 |

#### All 330 hot-zone judgment drops, by how they are punished

| eval before | forcing reply | delayed tactic | positional decay |
|---|---|---|---|
| <=0 | 63% | 23% | **14%** |
| 0 to +150 | 64% | 10% | 26% |
| +150 to +350 | 58% | 7% | 35% |
| +350 and up | 37% | 6% | **57%** |
| **overall** | **57%** | **12%** | **32%** |

#### What this changes

**The forcing layer is bigger than H2 alone said.** 57% forcing replies plus 12%
delayed tactics means **69% of the hot zone is tactical**. The pre-move check
takes the immediate 57% directly and the delayed 12% is the same skill run a
move deeper. This strengthens the case for the check as the first habit.

**There are two regimes, and the pre-move eval selects between them.** Level or
worse, the hot zone is 86% tactical and the check plus a little depth covers
nearly all of it. Above +350 it inverts: 57% positional decay, where no forcing
check and no amount of calculation depth helps.

**The +350 band belongs with the conversion problem, not the blunder problem.**
Forty positions where I was winning, played a considered quiet move, lost
>=200cp, and material never moved. That is the same failure as the 63.9%
conversion-from-won-positions figure and the 53.2% small-edge endgame number,
observed at move 17 instead of at endgame entry. It should stop being treated as
a residual of H2 and start counting as mechanism for the conversion target the
README already ranks second.

**Group P shrinks again by comparison.** In winning positions, hanging-material
errors were already capped at ~24% of blunders; this says most of what remains
up there is positional, not a missed tactic at any depth.

**Caveats.** The eval-band cut is post-hoc — built from the two-group difference
in the section above — so it wants a pre-specified re-test before it reorders the
drill queue. End cells are n=32 and n=44. A 10-ply window misses tactics that
take longer, which biases *toward* calling things positional; a 16-ply rerun
would test that. And this is depth-16 judgment about what should have happened
next, not a record of what did happen in the games.

## The opening book, recovered from move times

Added Aug 2026. `openings.py`. This is the first section of the README that
uses **no evals at all** for its main result, so the depth-12 caveat does not
touch it; the only engine work is the optional audit at the end, which is run
at depth 20 on a few dozen positions.

The method rests on one measured gap:

| | mean seconds |
|---|---|
| own moves inside the book | **1.38** |
| the first own move outside it | **2.53** |

n = 3,206 and 1,669 respectively. That separation is large enough that the
repertoire tree falls straight out of the clock data without any judgement
about which moves are good.

**Scope: 1,772 Lichess games, 2025-08-31 → 2026-08-19, 3+2 and 5+0**, from the
raw 2025 file plus the 2026 corpus. 882 White / 890 Black.

The raw file is a **convenience here, not a necessity**, and the command below
would produce the identical 1,772 games from `2025q3` + `2025q4` + the 2026
corpus — verified, 29 + 232 + 1,511. It is used because this analysis wants
clocks and not evals, so the cheaper file suffices; it is *not* used because
the annotated blocks are missing anything. Do not infer an eval gap in this
window from the file choice. There isn't one. **chess.com is excluded**: the export
gap means it contributes ~140 games to this window, which is too few to change
anything and enough to muddy the scope statement. Re-run with the two
chess.com blocks and `--user-map` if that ever matters.

Reproduce with:

```bash
python3 chess/scripts/openings.py \
  2025=chess/data/jamorgan_blitz_2025_raw.pgn.gz \
  2026=chess/data/jamorgan_blitz_2026_analyzed.pgn.gz \
  --since 2025-08-29 --min-reps 25 \
  --engine /home/claude/sf/x/usr/games/stockfish --engine-depth 20
```

`--tc` takes a comma-separated list (the `outcomes.py` convention, not
`longitudinal.py`'s). Default is `180+2,300+0`.

### Two things that will silently corrupt this if you rewrite it

**Nodes must be keyed by (colour, EPD), not EPD.** The position after `1.d4 e5`
arises both when he plays the Englund and when an opponent plays it against
him. Pooling the two gave `1.d4 e5 2.dxe5` a spurious 307 reps at 0.69 share —
the denominator was counting his Black games, where the move was not his to
make. Every share in the Englund lines was wrong until this was fixed. It is
the same class of error as the `CHESS_USER` silent-zero documented above:
plausible output, wrong population.

**Plies 1 and 2 carry no usable clock.** Lichess writes the initial clock for
both first moves regardless of what was actually spent, and only applies the
increment from ply 3 on. So `1.d4` and `1...c6` measure 0.00s by construction,
not by measurement. `openings.py` time-exempts those two plies and judges them
on share alone; an earlier version that did not divided by zero, which was
lucky — the quiet failure would have been to report every game as leaving book
at move 1.

### Validation gate

`openings.py` re-derives mean seconds per own move at moves 16–20 in the 2026
corpus before doing anything else, and hard-exits on mismatch:

| | measured | README |
|---|---|---|
| 180+2 | 8.37s | 8.4 |
| 300+0 | 7.78s | 7.8 |

Clock arithmetic is the single thing in this analysis that can be wrong
without looking wrong, so it is gated against a figure published from a
completely different script.

### First-move adherence is near-total, with a hole

| | | |
|---|---|---|
| 1.d4 as White | 881 / 882 | 99.9% |
| 1…c6 vs 1.e4 | 540 / 541 | 99.8% |
| 1…e5 vs 1.d4 | 254 / 256 | 99.2% |

Against anything else as Black there is **no settled reply at all**. 1.c4 (18
games) splits …e5/…Nc6/…d5 15/2/1; 1.e3 (12) splits …e5/…c6/…c5 6/5/1; 1.b3
(10) splits 7/2/1; 1.g3 (9) splits …d5/…e5 4/4. Adding 1.d3, 1.f4, 1.Nc3,
1.g4, 1.b4: **~70 games a year, book depth 0.** 1.Nf3 is the exception and is
prepared (…d5, 18 of 19).

### The book itself

Book node = ≥25 reps, top-move share ≥0.90, mean spend <3.0s. Descriptive, not
a pre-specified test; both thresholds are conventions, though 3.0s sits just
above twice the in-book mean rather than being picked freely.

**White — Accelerated London, depth 3, universal.** 2.Bf4 and 3.e3 against
literally every setup, and they are the fastest moves in the corpus:

| line | reps | mean s |
|---|---|---|
| 1.d4 d5 2.**Bf4** | 439 | 1.28 |
| 1.d4 Nf6 2.Bf4 d5 3.**e3** | 137 | 0.92 |
| 1.d4 d5 2.Bf4 Nc6 3.**e3** | 121 | 1.02 |
| 1.d4 e6 2.Bf4 d5 3.**e3** | 118 | 0.99 |
| 1.d4 Nf6 2.**Bf4** | 139 | 1.45 |
| 1.d4 e6 / g6 / c6 / d6 2.**Bf4** | 81 / 49 / 28 / 27 | ~1.4 |

**Black vs 1.e4 — Caro, depth 4–6.** 2…d5 is automatic against every second
move (2.d4 214×, 2.Nf3 189×, 2.Bc4 56×, 2.Nc3 36×, all ~1.3s).

| line | reps | mean s |
|---|---|---|
| 2.Nf3 d5 3.exd5 **cxd5** | 114 | 0.81 |
| 2.Bc4 d5 3.exd5 **cxd5** | 55 | 0.51 |
| 2.d4 d5 3.e5 c5 4.c3 **Nc6** | 53 | 1.09 |
| 2.d4 d5 3.exd5 **cxd5** | 52 | 1.40 |
| 2.d4 d5 3.e5 c5 4.c3 Nc6 5.Nf3 cxd4 6.cxd4 **Bg4** | 51 | 1.67 |

**Black vs 1.d4 — Englund, and the most interesting row in the section.** The
main line is played 100% of the time to move 8, but the clock climbs steadily:

| ply | move | reps | share | mean s |
|---|---|---|---|---|
| 3 | 2…Nc6 | 160 | 1.00 | 1.29 |
| 5 | 3…Qe7 | 128 | 0.98 | 1.55 |
| 7 | 4…Qb4+ | 51 | 1.00 | 1.39 |
| 9 | 5…Qxb2 | 42 | 1.00 | 1.81 |
| 11 | 6…Bb4 | 32 | 1.00 | **3.75** |
| 13 | 7…Qa3 | 27 | 1.00 | **3.41** |
| 15 | 8…Qa5 | 12 | 1.00 | **5.08** |

Share never drops. Spend nearly quadruples. **The moves are still known and
have stopped being trusted** — from move 6 on he is re-deriving a line he
plays unanimously. This is the one pattern in the section that the share
column alone would have missed entirely, and it is the argument for measuring
book by time rather than by move frequency.

### Book depth by family

| family | games | median depth |
|---|---|---|
| Black vs 1.e4 | 541 | 3 |
| White 1.d4 d5 | 439 | 3 |
| White 1.d4 Nf6 | 139 | 3 |
| Black vs 1.d4 | 256 | 2 |
| Black vs 1.Nf3 / 1.c4 / 1.e3 / 1.b3 | 19 / 18 / 12 / 10 | **0** |

Depth 2–3 sounds shallow and partly is an artifact of the ≥25-reps rule: the
tree fans out faster than reps accumulate, so a line can be genuinely known
and still fall below the bar. Read the per-line tables above, not this one,
for how deep any particular line runs. What the family table *is* good for is
the last row.

### Where the book stops

Nodes at ≥25 reps that fail the book test:

| line | reps | share | mean s | alternatives tried |
|---|---|---|---|---|
| 1.d4 d5 2.Bf4 Nc6 3.e3 Nf6 4.**?** | 78 | 0.63 | 3.76 | Nf3 49, c4 23, Bb5 4, Bd3, Be2 |
| 1.d4 c6 2.Bf4 d5 3.e3 Bf5 4.c4 e6 5.Nc3 Nf6 6.**?** | 25 | 0.56 | 3.14 | Qb3 14, Nf3 10, cxd5 |
| 1.d4 Nf6 2.Bf4 d6 3.e3 g6 4.h3 Bg7 5.**?** | 29 | 0.62 | 2.56 | Bh2 18, Nf3 8, c4 3 |
| 1.d4 g6 2.Bf4 Bg7 3.e3 Nf6 4.**?** | 50 | 0.82 | 1.71 | Nf3 41, c4 9 |
| 1.e4 c6 2.Nf3 d5 3.exd5 cxd5 4.d4 **?** | 88 | 0.86 | 1.21 | Nc6 76, Bg4 12 |
| …4.Nc3 Nc6 5.d4 Bg4 6.Be2 **?** | 28 | 0.68 | 2.53 | e6 19, Nf6 9 |
| 1.e4 c6 2.d4 d5 3.e5 c5 4.Nf3 Nc6 5.c3 **?** | 63 | 0.84 | 1.98 | cxd4 53, Bg4 10 |

The first row is the largest single hole in the repertoire: the standard
London tabiya, reached 78 times a year by two move orders, costing 3.76s and
resolved five different ways.

### The engine audit: is the fast move the right move?

Move times establish that a move is *prepared*. They say nothing about whether
it is *correct*, and that is the one question this method structurally cannot
answer. So `--engine` re-checks the top nodes at depth 20 with multipv 4 and
reports centipawns lost against the engine's first choice, from the mover's
point of view.

**44 of the 59 audited nodes are within 15cp of best.** The book is mostly
sound. The exceptions split into two kinds that must not be quoted as one
number:

**Repertoire choices, not errors.** `1.d4` (−16 vs 1.e4), `2.Bf4` (−19 vs
2.c4), `1…e5` the Englund itself (−101 vs 1…Nf6). These are the known price of
the openings, paid deliberately, and no amount of study removes them. Do not
report them as mistakes.

**Moves inside a chosen line that the engine dislikes:**

| line | reps | cost | engine prefers |
|---|---|---|---|
| Englund 5.Bd2 **Qxb2** | 42 | −62 | Qc5 |
| 1.d4 e5 2.d5 **f5** | 26 | −84 | Bc5 |
| 1.e4 c6 2.Bc4 d5 3.exd5 cxd5 4.Bb3 **a5** | 36 | −53 | Bf5 |
| 1.e4 c6 2.Nf3 d5 3.e5 **c5** | 47 | −34 | Bg4 |
| 1.d4 Nf6 2.Bf4 d6 3.**e3** | 33 | −28 | Nc3 |
| 1.e4 c6 2.Nf3 d5 3.exd5 cxd5 4.d4 Nc6 5.Bb5 **Bg4** | 33 | −24 | Qa5+ |

`Qxb2` is the one to take seriously: 42 reps a year, played in 1.81s at 100%
share, and the line it enters is exactly where the clock spend triples. That
is a single coherent story rather than six independent findings — the move he
is surest of walks into the position he has to solve from scratch every time.

**Caveats on the audit.** Depth 20 in the opening is not theory and the ranking
of near-equal moves at that depth is not stable; treat anything under ~30cp as
noise rather than a verdict, and check the named lines against an actual
reference before rewriting them. The `n × cost` column in the script output is
a sorting device, not a claim about rating points.

### What this does not establish

Nothing here is tested against **results**. Book depth is not shown to predict
score, the flagged moves are not shown to lose games, and no claim in this
section has been through a permutation test. It is a description of what is
prepared and what is not. The obvious follow-up — does leaving book early
predict anything downstream, controlling for opponent strength — is listed
under open threads and is not answered here.

The follow-up that would test it is written up as open thread 8, where the
clock half of it is closed on a power calculation before being run: own clock
at move 30 has sd ~42s, the predicted effect is 3–4s, and the corpus is short
by an order of magnitude. **The eval half has now been run — see the next
section. It is null.**

It also does not revisit the standing finding that **openings are a relative
strength and there is no reliable opening-phase deficit**. The gaps above are
gaps in *preparation*, measured in seconds; the eval-based work continues to
find no opening-phase problem, and the two are consistent. Time lost at move 4
is a clock cost, not an evaluation cost.

### Leaving book early does not produce a worse position

Thread 8 channel A, run Aug 2026. **Pre-specified in
`chess/scripts/thread8a_prespec.md`, which was written and committed before any
output was inspected** — read it rather than taking this section's word for the
rule.

```bash
python3 chess/scripts/thread8a.py /home/claude/features
```

Validation-gated on the `firstdrop.py` precedent, four gates, all hard-exit:
`openings.py`'s clock gate (8.37s / 7.78s at moves 16–20); the full-window
rebuild reproducing 1,772 games, in-book 1.38s, out-of-book 2.53s and `1.d4`
881/882; the features run being the 5,636-game eight-block one; and the
full-window eval@12 distribution (n = 1,641, sd 264 against a published ~1,643
and ~265). All four pass.

**Held-out by construction.** Book status is defined partly *by* move times, so
the node table is built on 2025-09-01 → 2026-04-30 (832 games) and only games
from 2026-05-01 → 2026-08-19 are scored (938 games, 871 with a usable eval@12).

Exposure is `report_depth`'s book depth, unchanged. Outcomes: **O1** `cp_after`
of own move 12 (primary — an own move's `cp_after` carries no POV trap),
**O2** share ≤ −100cp there, **O3** reached ≥ +200 in the middlegame. Test is
the within-family Spearman correlation, pooled sample-size-weighted, with
depth permuted **within family**, 10,000 draws, seed 23. Family is the control
that matters: book depth is close to determined by the opponent's choice, so an
uncontrolled correlation would mostly measure which openings are easy to face.
Five families cleared the pre-set ≥30-game bar (781 of 938 games).

| outcome | n | pooled rho | p |
|---|---|---|---|
| **O1 eval@12 (primary)** | 723 | **−0.056** | **0.14** |
| O2 share ≤ −100cp | 723 | +0.007 | 0.84 |
| O3 reached ≥ +200 | 781 | −0.081 | 0.023 |

**Null on the pre-specified rule** (p < 0.01 on O1). O3 does not clear 0.01
either, so there is not even a flag to log. Covariate check passed without
needing the robustness run: pooled rho(depth, opp_elo) = +0.054, below the
0.10 trigger.

#### Resolution, and a correction to the published figure

**This test detects an 80cp difference** at 80% power, alpha 0.01, two-sided.

The open-threads section published 45cp pooled and 64–90cp within family. That
table is computed on all **1,772 full-window games**; the held-out design
scores only 938 of them, and the median split lands 150 shallow against 573
deep. **The real held-out resolution is 80cp, not 45cp**, and the earlier
figure should not be quoted for this test. A null is worth nothing without its
resolution attached — so: no effect larger than ~80cp, and nothing about
effects smaller than that.

#### The direction is the informative part

All three point estimates lean **opposite** to the hypothesis — deeper book
associates with marginally *worse* eval@12 and *fewer* winning middlegames, not
better. Descriptively, shallow games average +48cp at move 12 against deep
games' +25cp. None of this is significant and none of it should be quoted as an
effect. What it does rule out is a real benefit sitting just under the
resolution floor: if leaving book early cost 40–70cp, the point estimates would
lean the other way and simply fail to clear p < 0.01. They do not.

This is consistent with everything else the project has found about the
opening. Preparation gaps cost **seconds**, not centipawns.

#### Three limitations, stated plainly

1. **The held-out node table is thin.** 832 training games against the
   published 1,772-game tree, so with `min_reps` 25 the book is sparser and
   depth compresses: max observed depth is 4, and 42% of test games sit at
   depth 3. That is measurement noise in the exposure and it biases **toward**
   null. Relaxing `min_reps` would fix it and would also be post-hoc tuning of
   the instrument after seeing the answer; it was not done.
2. **Two of the five included families have a degenerate median split**
   (`White 1.d4 Nf6` and `1.d4 e6` have zero shallow games), so they contribute
   to the rank-correlation test but nothing to the descriptive table.
3. **The 157 dropped games are the interesting ones.** Every family below the
   30-game bar is a rare opponent first move — exactly the `1.c4 / 1.e3 / 1.b3`
   territory where `openings.py` found book depth 0. The design cannot say
   anything about the unprepared openings, because there are not enough of
   them. That is the same ~70-games-a-year hole the openings section already
   records, seen from the other side.

#### One post-hoc observation, deliberately not promoted

`Black vs 1.d4` is the one family where the descriptive split separates: +46cp
shallow against −53cp deep, n = 49/68. That is the Englund, and going deeper in
it means reaching `5...Qxb2` — which the engine audit independently flagged at
−62cp against `Qc5`, at 42 reps a year and 100% share.

Two independent-looking things pointing the same way is exactly the shape of
the three findings already retracted here. It is one family out of five, it was
spotted by eye after the test came back null, the pooled test it sits inside is
null, and n = 68 in the deep arm. **Not a finding. Do not build on it.** If it
is ever worth pursuing, the pre-specified version is a single-family test of
the Englund main line against the `Qc5` alternative, on a block that does not
include these games.

## Error rate by position bucket

Run 2026-10-22. **Pre-specified in `chess/scripts/buckets_prespec.md`,
committed before any per-block value existed.** Asks whether the plateau's
flatness hides movement inside study-shaped categories.

```bash
python3 chess/scripts/features.py 2024H2=h2.pgn Q1-2025=q1.pgn Q2-2025=q2.pgn \
  Q3-2025=q3.pgn Q4-2025=q4.pgn 2026=corpus.pgn --tc 180+2,300+0 \
  --emit-fens all --out /home/claude/featlic          # 4,691 games / 155,192 rows
python3 chess/scripts/matedanger.py /home/claude/featlic md.csv --workers 2   # ~50 min
python3 chess/scripts/buckets.py /home/claude/featlic md.csv
```

Ten buckets on the position before the own move, first rule wins: M1 mate for
me, M3 mate against me (cannot err; not tested), M2 mate danger (null-move
depth-12 mate threat, or a legal move allows mate in one, or in check and a
legal move leads to an engine-seen mate), opening (fullmove <= 12), EG
ahead/level/behind (npm_light <= 14, `bucket_of` bands), MG winning/level/
losing (+-150). Primary error = `wp_error >= 0.15`; co-primary = mean
`max(wp_error, 0)`; `drop_cp >= 200` secondary. Slope over block midpoint
dates, game-level label shuffle, 20,000 draws, seed 23, Holm over 18 tests,
and the 3+2-only slope must share the sign.

M2 scan flags 1,254 of the 1,518 known walked-into-mate positions (83%; rules
a+b alone reached 1,055 in the coverage test). M2 is ~5% of moves.

**Result: one of 18 passes, and it is composition, not a decline.**

| bucket | P1 2024 H2 -> 2026 | P2 2024 H2 -> 2026 | raw p (P1 / P2) | Holm |
|---|---|---|---|---|
| MG winning | 12.45 -> 10.51% | 6.65 -> 5.68 | 0.007 / 0.004 | 0.105 / 0.069 |
| M2 mate danger | 10.48 -> 13.13% | 6.15 -> 6.92 | 0.006 / 0.085 | 0.090 / 1.0 |
| M1 mate for me | 8.92 -> 5.69% | 4.93 -> 3.80 | 0.065 / 0.13 | 0.85 / 1.0 |
| EG behind | 2.03 -> 1.97% | **2.30 -> 2.53** | 0.83 / **0.0002** | 1.0 / **0.004** |
| all others | flat | flat | >= 0.06 | 1.0 |

- **EG behind P2 passes the rule and is composition.** 2026 has fewer hopeless
  endgames (share below -6: 31% -> 21%, mean eval -621 -> -473); a less lost
  position has more win chance to lose per move. Standardized to the pooled
  eval-band mix (post hoc): 2.42 -> 2.36, flat. Its P1 is flat. Do not quote
  as a decline.
- **MG winning improving is the one survivor of the composition check, and it
  is not established.** Fails Holm on both metrics; standardized by eval band
  (post hoc) it holds, 12.57 -> 10.45%. Driven by Q4 2025 and 2026. Note it
  sits in group F's target area, so the treatment block cannot serve as a
  clean replication for it — any F effect would be confounded with it.
- M2's rise is the Q4 2025 block (15.07%, 365 moves) plus a composition shift
  (mean eval -410 -> -147); standardized 11.35 -> 12.03, flat.
- Endgame buckets do not carry the published move-26+ improvement on the win-
  chance measure. The `drop_cp >= 200` column falls most in EG behind and MG
  losing, positions where two pawns barely matter — consistent with that
  improvement being partly in cheap moves. Exploratory, not tested.

Resolution: 95% endpoint intervals (2026 minus 2024 H2) run about +-0.6 pts
(opening, EG behind) to +-2-4 pts (MG and EG level/ahead buckets) to +-5 pts
(mate buckets). Changes of a point or less are invisible outside the opening.

Sandbox note: the PyPI `chess` package failed to build on Python 3.13 here
(`install_layout`). Installing python-chess 1.11.2 by copying the `chess/`
folder from its sdist into site-packages works; 1.10.0 breaks `hanging.see`.

### Opponents as a same-rating benchmark

Run 2026-10-22, **exploratory, not pre-specified.** Same pipeline with the
opponent as the player: copy the six settled PGNs with every non-`jamorgan`
White/Black tag rewritten to `OPPONENT`, run `features.py --user-map
<each block>=OPPONENT --emit-fens all` (4,691 games / 155,008 rows), then
`matedanger.py`, then `vsopp.py SCRATCH` (expects `featlic`, `featopp`,
`matedanger.csv`, `md_opp.csv` under SCRATCH). Opponents match his rating in
every block (pooled 1351 vs 1352), so their rates are the benchmark.

P1 (wp drop >= 15), pooled plateau, me vs opp, 95% game-bootstrap interval on
the difference (games resampled jointly — both sides played the same games):

| bucket | me | opp | diff |
|---|---|---|---|
| Opening | 3.85% | 4.30% | **−0.45 [−0.63, −0.26]** |
| MG winning | 11.74 | 12.35 | −0.62 [−1.55, +0.30] |
| MG level | 13.00 | 12.56 | +0.44 [−0.40, +1.31] |
| EG ahead | 7.34 | 6.21 | **+1.13 [+0.54, +1.75]** |
| EG level | 10.38 | 8.74 | **+1.64 [+0.77, +2.57]** |
| M1 mate for me | 6.80 | 5.47 | +1.34 [−0.11, +2.76] |
| M2 mate danger | 11.67 | 11.18 | +0.48 [−0.65, +1.65] |
| MG losing / EG behind | ~3.5 / ~1.9 | ~3.3 / ~1.8 | within ±0.2 |

**Endgames are the relative weakness, and it is not the clock.** He has ~13s
less on the clock in endgames (median 62–63s vs 75–77s, 3+2), but
standardizing the opponent's rate to his clock-band mix leaves the gap intact
(EG ahead 7.60 vs 6.01%, EG level 10.16 vs 8.71%), and he is worse in every
clock band. EG level composition is matched (mean eval +1 vs +3cp, npm 7.1
both); in EG ahead his leads are slightly smaller (+615 vs +655cp), too little
to make 1.1 pp. Note this is per-move accuracy against same-rated players in
the same games — a different measure from `material.py`'s score-vs-benchmark
curve, which found par from npm 11 down. Both can hold: he makes more endgame
errors and gets them back on opponents' errors elsewhere.

Mate danger is level-wide, not his: opponents err there at the same ~11%.

**Opponent strength.** Split at the opponent-rating median (1358; halves
1041–1358 mean 1293, 1359–1617 mean 1412, ~120 apart): the stronger half
errs less in the opening (4.04 vs 4.55%), level middlegames (11.8 vs 13.4%)
and mate-for-me (4.4 vs 6.5%); endgame buckets barely differ. His own rates
are the same against both halves. The day-of-game split (opp − me at median,
mean gaps +37/−33) shows the same pattern, smaller.

#### By opponent-rating quartile (exploratory)

Same data, `opp_elo` quartiles (1041–1305 / 1306–1358 / 1359–1402 /
1403–1617, ~1,170 games each, means 1252 / 1334 / 1381 / 1443). Opponents'
P1 falls with rating in most buckets — opening 4.5 -> 3.9, MG level
13.9 -> 11.8, EG level 9.8 -> 7.7, M1 6.2 -> 4.1, M2 12.2 -> 10.4 — while his
own rates are flat across all four (his own rating is 120 points higher in Q4
games than Q1 games; consistent with the random-walk reading of plateau
excursions). His opening rate (3.7–4.1) sits with the top quartile; his EG
ahead/level rates (7.1–7.5 / 10.2–10.5) sit above even the bottom quartile's
(6.7 / 9.8). Cell intervals are ~+-1 pt in the endgame buckets, so "below the
bottom quartile" is a direction, not a rating estimate.

### Opening errors are almost never repeats (exploratory)

Plateau blocks, own moves 1–12, P1 errors: 2,190 errors from 2,087 distinct
positions (keyed on the first four FEN fields). 7.4% come from a position he
erred in more than once; 1.9% from positions reached 20+ times. Errors pile up
toward move 12 (32 at own move 2, 451 at own move 12). The repeats, each
confirmed at depth 18: Englund 2.Nf3 Nc6 (18 of 24; 2...exd4 fine); 2.dxe5 Nc6
3.Nf3 Qe7 4.e3 Qb4+ (6 of 7; 4...Nxe5 fine); in the 4.Bf4 Qb4+ 5.Bd2 Qxb2 line,
7.Bxb4 Qxa1 (3/3) and 7.Nd5 Bxd2+ 8.Nxd2 Qxe5 (5/5); as White 1.d4 e5 2.Bf4
(4/4, ~46 pts); Caro Panov 4.c4 Nc6 5.Nc3 Bf5 (5/5; 5...Nf6 fine); Advance
6.cxd4 Bg4 7.h3 Bh5 (4/5; 7...Bxf3 better). The Englund trap line is the only
place where an error follows within a few moves at well above base rate
(12–17% vs ~4%). Scratch script, not committed — the result is the table.

### Study dose and the opening edge

Run 2026-10-23. **Pre-specified in `chess/scripts/studydose_prespec.md`,
committed before any family-level value was computed.** Justin's study
history, stated first: London a lot of videos, Caro a medium amount with weak
understanding (Advance vs Exchange undifferentiated), Englund none. Prediction:
the edge over same-rated opponents (`D` = his P1 minus opponent P1, same
games, own moves 1–12, mate scores excluded, M2 not removed) shrinks London →
Caro → Englund.

```bash
python3 chess/scripts/studydose.py featlic featopp 2024h2.pgn 2025q1.pgn \
  2025q2.pgn 2025q3.pgn 2025q4.pgn 2026.pgn
```

Gates: 4,691 / 155,192 (him) and 4,691 / 155,008 (opponents), no game on or
after 2026-09-03. Families: London 2,152 games, Caro 1,446, Englund 654,
Englund-as-White 189, other 250.

| family | P1 me | P1 opp | D [95%] | P2 D [95%] (exploratory) |
|---|---|---|---|---|
| London | 3.75 | 4.54 | **−0.78** [−1.05, −0.51] | −0.48 [−0.55, −0.41] |
| Caro | 3.49 | 3.38 | **+0.11** [−0.19, +0.41] | −0.28 [−0.36, −0.20] |
| Englund | 4.96 | 6.25 | **−1.29** [−1.85, −0.72] | −0.03 [−0.20, +0.14] |
| Caro Advance | 3.09 | 3.18 | −0.09 [−0.61, +0.43] | −0.42 |
| Caro Exchange | 2.83 | 3.08 | −0.24 [−0.64, +0.17] | −0.41 |
| Englund as White | 4.29 | 4.78 | −0.49 [−1.42, +0.47] | −1.16 |

- **Primary, D_Englund − D_London > 0: fails.** −0.50 pts, one-sided p = 0.94;
  detectable at 80% power ~1.0 pt. On big mistakes the Englund edge is, if
  anything, the largest — opponents' P1 is 6.25%, the highest of any family,
  consistent with an unfamiliar, trappy line.
- **Secondary, D_Caro − D_London > 0: passes.** +0.89 pts [+0.48, +1.29],
  one-sided p < 0.0001 (0 of 10,000 draws); detectable ~0.65 pt. The London
  edge is absent in the Caro. Confounded with colour (Caro is Black) — but the
  Englund, also Black, has the largest P1 edge, so colour alone does not
  explain it.
- Predicted order on P1: no. **On P2 (exploratory) the order holds exactly**
  (−0.48 / −0.28 / −0.03), every contrast clearing 0.01. Read: in the Englund
  opponents blow up more often, and he leaks the difference back in smaller
  losses. Exploratory; not a finding.
- Advance vs Exchange: no difference on either metric (P1 +0.15, p = 0.32;
  resolution ~1 pt). Self-reported confusion between them does not show up as
  a gap between them.

Study dose is self-reported, three levels, and confounded with everything else
that differs between the openings; the secondary pass is consistent with the
study hypothesis, not proof of it.

### Viewing history against the opening edge (exploratory)

Run 2026-10-23 on Justin's YouTube chess watch history (737 entries,
2022-09 → 2026-10; not committed — personal browsing data). **Not
pre-specified.** Eras were cut from the viewing log before any play metric
was computed for them, but the analysis is post hoc and one window.

Viewing, by title keyword: London 118 (chessbrah "Grandmaster Teaches the
London" series ~75 of them, binge 2024-01-24 → 03-25, re-watch Aug–Oct 2024);
Caro 74 (IM Alex Banzea ~50, Naroditsky ~13, Gotham ~6; clusters Sep 2023,
Dec 2023 → Apr 2024, Mar → May 2025); Englund 10 (Jul 2023 → Feb 2024, mostly
"busting the Englund"; Justin recalled none); endgame ~6 before 2026-10.
Almost nothing since mid-2025.

**Adoption follows viewing.** First London game 2023-05-11, six days after the
first Gotham London video; first Caro games 2023-06-26, the same day as
Gotham's Caro video (14:20 UTC, games that day); Englund adoption from Mar
2024, a month after two pro-Englund videos on 2024-02-16.

Opening edge (own moves 1–12, P1, scope as `studydose`, all 3+2/5+0 blocks
both sites, chess.com 5+0 tagged `300`):

| London era | games | me | opp | D [95%] |
|---|---|---|---|---|
| 2023-06 → 2024-01-23 | 523 | 5.33 | 6.33 | −0.98 [−1.59, −0.34] |
| **chessbrah binge** 2024-01-24 → 03-31 | 123 | **3.80** | 7.41 | **−3.61** [−5.02, −2.20] |
| Apr → Dec 2024 | 697 | 3.90 | 4.75 | −0.86 [−1.35, −0.34] |
| 2025–26 | 1,877 | 3.69 | 4.50 | −0.81 [−1.10, −0.52] |

His London rate drops to its permanent level during the binge, at a mean
rating of ~750, and does not move again through 1350; the edge then shrinks
because opponents improve. Caro in the same window: 4.48 vs 4.56 (D −0.08);
his Caro rate falls more gradually (5.44 → 4.48 → 3.52 → 3.51) and tracks
opponents throughout. 100 of the 123 binge games are chess.com 5+0, but Caro
in the same pool and window shows no jump, and 2023 chess.com London (310
games) sits at −0.98. Confounded with general improvement at a steep part of
the rating curve; not a finding.

## How improvers improved: the player panel (thread 9)

Run 2026-10-23. **Pre-specified in `chess/scripts/panel_prespec.md`, committed
before the panel was selected.** Question, in Justin's words: among players
in his range who gained a lot of rating in a year, did they improve
everything at once, push their best area further, or patch their weakest?

Panel: Lichess open database, Sep 2025 vs Sep 2026, rated 3+2/5+0
non-arena, >=150 games in both months, Sep 2025 mean 1150-1750. Improvers
gained +150 to +300 and are still >= +100 today; controls stayed within +-50,
matched on Sep 2025 rating (+-30) and volume. 447 pairs qualified; ranks
1-40 annotated (depth 12, SF16), 4 failed the area rule on move counts and
were replaced by ranks 41-44. Pipeline: `panel_index.sh` -> `panel_select.py`
-> `panel_extract.sh` -> `panel_anon.py` -> `panel_annotate.py` ->
`panel_analyze.py prep|test`. Ids are keyed hashes; the key and secret are
held by Justin, not the repo. Output: `chess/data/panel/result_look1_40pairs.txt`.

Method in one line: six position areas (opening, MG level, MG winning, EG
ahead, EG level, mate danger), P1 error rate on the log-odds scale, each
player's best/worst area judged against same-rated panel peers on one half
of their Sep 2025 games, change measured on the other half (cross-fitted, so
picking the worst area cannot manufacture its improvement), improvers minus
matched controls.

**Result: H-all, by the pre-specified rule — and close to the H-weakness
line.**

| quantity (improvers minus controls) | value | 95% | p |
|---|---|---|---|
| gate: overall improvement, log-odds | **+0.100** | [+0.052, +0.147] | 0.0002 |
| primary: beta (tilt toward weak areas) | +0.212 | [+0.007, +0.422] | 0.060 |
| companion: worst minus best area | +0.097 | [−0.032, +0.237] | 0.19 |

- The gate passes clearly: improvers make ~10% fewer errors (relative) than
  matched controls a year on.
- beta misses the 0.029 bar (two-look Pocock), its interval sits inside the
  ±0.5 margin, and all six areas improved, so the rule returns H-all. The
  point estimate leans toward weaknesses and the bootstrap interval barely
  excludes zero; read as "broad improvement, possibly with a modest lean
  toward weak areas that this panel cannot confirm." Not "no lean".
- A resolved result does not trigger the 80-pair extension (pre-spec). Do
  not run it to chase the lean; a new pre-spec would be needed.
- Per-area excess (Holm across six): **opening +0.18, Holm p = 0.001** — the
  only area that clears on its own; MG level +0.13 (Holm 0.057), mate danger
  +0.13 (0.20), EG ahead +0.07, MG winning +0.05, EG level +0.06.
- Repertoire: improvers' ECO overlap between the two Septembers is 0.54
  against controls' 0.71 — improvers changed openings more. Dropping the
  bottom-20% overlap pairs leaves beta at +0.28 (p = 0.059), same direction.
  The opening gain is therefore not obviously the "new repertoire bedding
  in" artifact, but the two are entangled and this design cannot separate
  them. Improvers' opening positions also got slightly *less* favourable
  (mean +20 -> +11cp) while their opening errors fell (post hoc,
  descriptive).
- Composition of MG winning / EG ahead shifted a little for improvers (mean
  eval down 20-40cp); per-area figures there carry that caveat.
- **The 3+2-only robustness check is empty by construction**: two-thirds of
  panel games are 5+0 and half the players play almost no 3+2, so n = 3.
  Inherited from the corpus pre-specs, where 3+2 dominates; it decides
  nothing. A future panel pre-spec should use 5+0-only instead.
- Provisional 36-pair run (before replacements) is kept at
  `chess/data/panel/provisional_36pairs.txt`; same verdict, same ordering.

Resolution: per-area excess ±0.09-0.14 log-odds (about a point at a 10%
base rate); beta ±0.21. A lean of ~0.2 is at the edge of what 40 pairs can
see.

#### How much do players' profiles differ? (exploratory, 2026-10-24)

`panel_variation.py`, same 80 players, Sep 2025. Relative strength per area
= log-odds P1 rate minus the rating-expected fit. True spread = observed
variance minus binomial noise. Split-half r = A-half vs B-half agreement.

| area | true SD | 1 SD at base rate | split-half r |
|---|---|---|---|
| Opening | 0.31 | 3.4 / 4.5 / 6.0% | 0.77 |
| MG level | 0.27 | 10.5 / 13.3 / 16.7% | 0.66 |
| MG winning | 0.20 | 11.4 / 13.7 / 16.3% | 0.50 |
| EG ahead | 0.20 | 5.9 / 7.1 / 8.6% | 0.24 |
| EG level | 0.19 | 8.0 / 9.5 / 11.3% | 0.22 |
| M2 mate danger | 0.20 | 10.6 / 12.6 / 15.0% | 0.30 |

- Real differences exist in every area, largest in the opening and level
  middlegame, where a month of games measures them reliably. Endgame and
  mate-danger profiles are mostly noise at 75-150 games.
- Areas share a factor: opening and MG level correlate 0.79, EG level joins
  at ~0.5-0.6. Players who are accurate for their rating in one tend to be
  in the others. Mate danger alone runs slightly opposite (r ~ -0.2;
  unexplained, possibly composition).
- Best/worst area picked on one half matches the other half 39% / 24% of
  the time against ~17% chance. **This qualifies the H-all verdict**: the
  weak-area classification the test relies on is noisy, especially in the
  endgame and mate buckets, which pushes any real tilt toward zero. H-all
  stands under the rule; "no tilt" would overread it.
- Improvers and controls had the same profile spread in Sep 2025 (0.55 vs
  0.57 log-odds best-to-worst).

#### Did improvers fix their endgames? Barely (exploratory, 2026-10-24)

`panel_endgame.py`. Pooled P1 rates, Sep 2025 -> Sep 2026, pair bootstrap:

- EG ahead: improvers 6.76 -> 6.70%, controls 7.00 -> 7.33%; difference in
  change −0.40 pts [−0.90, +0.11]. Standardized to a common eval-band mix
  (post hoc): improvers 7.00 -> 6.60%, controls 6.96 -> 7.24%.
- EG level: improvers 9.02 -> 8.40%, controls 8.83 -> 8.98%; −0.76 pts
  [−1.70, +0.26].
- Opening, for contrast: improvers 4.58 -> 3.69%, controls 4.42 -> 4.35%;
  −0.81 pts [−1.19, −0.42].

Improvers' endgames moved ~5-7% relative; their openings ~19%. Part of the
endgame "excess" is controls drifting slightly worse. Neither endgame
interval excludes zero. Endgame-weak improvers (profile on half A, ≥60
moves, looser than the pre-spec) did not improve endgames more than
endgame-strong ones. Read with the reliability caveat above: endgame
profiles are noisy per player.

#### Opening change: marker or mechanism? (exploratory, 2026-10-24)

`panel_explore.py`. Two hypotheses from Justin: improvers simply got better
at chess generally; or opening exploration reflects a curiosity that builds
general understanding.

- ECO overlap mixes in the opponent's choices, which shift with rating. On
  the player's **own** choices only (1st move as White, reply to 1.e4 and to
  1.d4), improvers still changed more: overlap 0.75 vs 0.91, pair excess
  −0.16 [−0.26, −0.07], p = 0.003. The repertoire change is theirs.
- Improvement outside the opening is real: mean excess over the five
  non-opening areas +0.083 [+0.031, +0.134], p = 0.004. Supports "got
  better generally".
- But **within** each group, how much a player changed openings does not
  track how much they improved elsewhere (improvers rho +0.00, controls
  −0.05) or in the opening (+0.12 / −0.12), or how much rating they gained
  (improvers −0.25, p = 0.11, wrong sign). The all-80 rho with gain (+0.28)
  is just the group difference.
- Reading: opening change goes with being in an improving phase but shows
  no dose-response, so it looks like a marker (common cause, or the result
  of improving) rather than the engine of general improvement. n = 40 per
  group detects rho of roughly 0.4 or more; a modest dose-response would
  be missed.

#### Mate detection, strictly defined (exploratory, 2026-10-24)

`panel_mate.py` (needs `/home/claude/featme` = features.py on Q3-2025,
Q4-2025, 2026). Two strict measures, depth-12 mate scores:
*kept* = had a forced mate and still has one after the move; *walked* =
non-mate position, move allows a forced mate against.

- Panel: kept 74.1 -> 74.7% (improvers) vs 73.9 -> 74.3% (controls),
  difference in change +0.19 pts [−2.13, +2.54]. Walked into mate
  9.84 -> 9.24 vs 10.74 -> 10.03 per 1,000 moves, +0.11 [−0.94, +1.22];
  within mate-danger positions 13.9 -> 13.2% vs 14.9 -> 14.2%, −0.07
  [−1.22, +1.18]. **Climbers did not get better at mate detection.** The
  borderline M2 improvement in the main test is the 15-point blunder rate in
  positions where mate is in the air, mostly non-mate blunders.
- Justin (2,106 plateau games): kept 74.9% [72.1, 77.7], same as the panel;
  walked 8.79 per 1,000 [7.87, 9.73], at or a little better than the panel
  (improvers 9.84 [7.99, 11.79], controls 10.74 [9.34, 12.19]). Mate
  detection is not his bottleneck. Kept-rate misses are mostly mate-in-N
  traded for a still-winning eval, not errors; the figure is for
  comparison, not an error rate.

Engineering notes: the sandbox proxy drops long downloads at random
(`server_draining`, after 12-48 min); the database files are multi-frame
zstd, so `panel_extract_loop.sh` resumes at a frame boundary and
`panel_anon.py` dedupes. Extract counts matched the index exactly (81,646 /
81,319; 480/480 player-months). Annotation ran at ~1.5 s/game here, half the
README's 2.9; the mate scan was the slow step (~4 h for 1.2M rows).

## Colour, repertoire, and the Englund (exploratory, 2026-10-24)

Three questions from one session. **None pre-specified**; all three are leads
at best. Read the scope lines before quoting anything.

### Middlegame error rate by colour and family

```bash
python3 chess/scripts/mgcolour.py featlic featopp 2024h2.pgn 2025q1.pgn \
  2025q2.pgn 2025q3.pgn 2025q4.pgn 2026.pgn
```

`featlic` / `featopp` are the six-block runs from the vsopp section (gate:
4,691 games; 155,192 / 155,008 rows — reproduced in a fresh sandbox). MG =
fullmove > 12, `npm_light` > 14, mate scores excluded; **M2 not removed** (no
`matedanger.py` pass; opponents err there at the same rate). Rates
standardized to his pooled MG band mix (winning 39% / level 35% / losing 26%,
±150cp), so a family that lands him in more winning positions is not
penalized for their higher base rate. 39,037 own MG moves. Game bootstrap,
5,000 draws, seed 23.

| P1, MG | me | opp | D [95%] |
|---|---|---|---|
| White | 10.95 | 11.10 | −0.15 [−0.80, +0.49] |
| Black | 10.45 | 10.18 | +0.27 [−0.33, +0.86] |
| London | 10.86 | 11.04 | −0.18 [−0.84, +0.50] |
| Caro | 10.09 | 10.18 | −0.09 [−0.79, +0.62] |
| Englund | 11.29 | 9.73 | **+1.56 [+0.26, +2.82]** |
| Englund as White (189 games) | 13.54 | 12.59 | +0.95 [−2.17, +4.12] |

- **Colour: nothing.** Own rate White − Black +0.50 [−0.23, +1.24], p ~0.18,
  and opponents show the same gap; D difference −0.42, p ~0.34. Resolution
  ~1 pt on the own-rate contrast.
- **London vs Caro: position type, not him.** London MGs carry a higher own
  rate (+0.77, p ~0.06) but D is identical (−0.10, p ~0.83).
- **Englund is the one family with a positive D.** D_Englund − D_London +1.74
  (p ~0.018), − D_Caro +1.64 (p ~0.026); P2 agrees (D +0.53 [+0.08, +1.00]).
  Ten-ish contrasts, post hoc, nothing at 0.01: **a lead, not a finding.** It
  matches the studydose exploratory P2 read — opponents blow up more in the
  Englund opening (P1 6.25%, the highest of any family) and he leaks part of
  it back later.
- **Net result is par.** Score vs Elo expectation over the same 4,691 games:
  London 50.5% vs 49.8%, Caro 49.2% vs 50.0%, Englund 50.6% vs 50.0% (n =
  2,152 / 1,446 / 654; every interval ±2–4 pts). The MG leak is one side of a
  balanced ledger and does not by itself argue for dropping the opening.

### Does the Englund's edge fade with the opponent's rating? (panel)

```bash
mkdir raw && tar xzf chess/data/panel/raw_2509.tar.gz -C raw \
  && tar xzf chess/data/panel/raw_2609.tar.gz -C raw
python3 chess/scripts/englundpanel.py raw
```

Every 3+2/5+0 1.d4 game in the raw panel files, deduped by GameId: 25,692
games, 2,328 with 1…e5. No evals. Outcome = Black's score − Elo expectation;
**edge** = Englund over − over of every other reply at the same White rating
(cancels White's first-move edge).

| White Elo | Englund n | edge | Black quick win, E / other | 2.dxe5 |
|---|---|---|---|---|
| < 1250 | 323 | +3.1 | 22.0 / 15.6% | 52% |
| 1250–1449 | 1,013 | +4.0 | 22.2 / 14.8% | 61% |
| 1450–1649 | 763 | +2.3 | 20.2 / 12.2% | 68% |
| 1650+ | 229 | −3.2 | 19.7 / 11.7% | 70% |

Linear fit (`over ~ E + x + E:x`, x = (WhiteElo − 1450)/200), bootstrap over
panel players since Englund games cluster on the players who choose it:
edge **+4.3 [+1.3, +7.6] at 1250, +2.4 [+0.1, +4.8] at 1450, +0.5 [−3.4,
+4.6] at 1650**; slope −1.9 per 200 Elo [−4.7, +0.9], one-sided p = 0.081.

- Suggestive fade, not established. The 1650+ cell is 229 games.
- "Quick win" (Black wins in ≤ 25 moves) is a crude no-engine trap proxy. It
  stays ~20% at every rating while it falls for other replies, and stronger
  players accept with 2.dxe5 *more* often. So the traps keep landing; if the
  edge fades it is plausibly in the games where the trap fails. Inference, not
  tested.
- Self-selection: the 1…e5 players are whoever chose it, possibly
  specialists. The panel was selected for volume (≥150 games/month) for
  thread 9, not for this.
- Practical read: at his opponents' level (1350–1450) the edge is still small
  and positive; a reason to recheck past ~1600, not to drop it now.

### Panel players who use his openings, and what else works for them

```bash
python3 chess/scripts/panelrep.py raw
```

104,347 panel-player games, 240 players, the panel player's own choices only
(OPP is anonymous). London = 1.d4 with Bf4 in White's first three moves, no
c4 before it. Outcome = score − Elo expectation **demeaned within
player-month**: panel players were selected on rating change, so improvers
over-score all month, and without demeaning an opening used mostly in the
improving month would look good for that reason alone. "Sometimes" = 5–95%
of that context and ≥ 10 games; alternatives need ≥ 10 games per player;
contrasts are within player (alternative − his family), harmonic-n weighted,
bootstrap over players.

| | tried it | main weapon (>95%) | sometimes | panel context share |
|---|---|---|---|---|
| London | 73 / 240 | 1 | 30 | 6.8% of White games |
| Caro | 53 | 8 | 12 | 5.3% of replies to 1.e4 |
| Englund | 86 | 7 | 27 | 10.0% of replies to 1.d4 |

Within-player, alternative minus his family, points per 100 games:

| context | alternative | players | games | vs his family [95%] |
|---|---|---|---|---|
| White | other 1.d4 | 29 | 1,692 | −2.9 [−6.0, +0.3] |
| White | 1.e4 | 11 | 1,215 | −2.3 [−7.5, +2.3] |
| vs 1.e4 | Sicilian | 4 | 208 | **−10.0 [−15.2, −5.4]** |
| vs 1.e4 | 1…e5 | 5 | 423 | −1.1 [−13.3, +10.8] |
| vs 1.e4 | French | 3 | 109 | +5.6 [−8.8, +30.9] |
| vs 1.d4 | 1…d5 | 13 | 329 | +4.5 [−3.0, +13.3] |
| vs 1.d4 | 1…g6/d6 | 3 | 87 | −7.5 [−28.9, +5.1] |

Rows with ≤ 2 players omitted (script prints them).

- **Nobody who mixes in his openings does reliably better with something
  else.** London users' other choices lean slightly worse than their London.
  The Sicilian row excludes zero but is 4 players. 1…d5 for Englund users is
  the only alternative leaning better and is not distinguishable from par.
- Choice is not random: players pick openings per opponent, mood and month,
  so these contrasts carry selection the design cannot remove.
- The thinness is the result: in a 1150–1750 sample only 1, 8 and 7 players
  use these as a main weapon.

## Where study time should pay off: combining the bucket results (exploratory, 2026-10-24)

**Not pre-specified.** Justin's question: combine how much each area costs,
how he stands against same-rated players, and how much the panel's improvers
improved each area, to rank where time is most likely to add wins. Answer:
**converting winning endgames (EG ahead)**, with level middlegames second.
The ranking rests mostly on his own, well-measured stakes and his standing vs
peers; the panel's area-by-area improvability is not distinguishable from
noise.

```bash
python3 chess/scripts/features.py 2024H2=h2.pgn ... 2026=corpus.pgn \
  --tc 180+2,300+0 --emit-fens all --out featlic        # gate 4,691 / 155,192
python3 chess/scripts/payoff_stakes.py featlic OUT       # [md.csv] optional
python3 chess/scripts/payoff_model.py OUT/stakes_curve.csv pooled 0.212
```

**Inputs per area.** (1) Stakes = P1 errors per game × realized cost per
error, from `payoff_stakes.py`. Two costs: *curve* = drop in his own
empirical conversion curve (final score by engine win-prob, per phase) —
blitz converts much less than the engine says (wp 0.83 → score 0.62 MG,
0.66 EG); *matched* = within quintiles of win-prob at bucket entry, slope of
game score on number of P1 errors in the bucket (nets out recovery; smaller).
A naive game-level regression of score on error counts was tried and
discarded: errors in a bucket are selected on reaching it (EG-ahead errors
only happen in games already being won). (2) Standing R = logit(his P1) −
logit(opponents' P1), the vsopp table. (3) Improvability = thread 9
per-area excess (improver − control, log-odds), plus the panel tilt beta ×
R. Monte Carlo over excess, beta and the vsopp difference.

**Per-area excess is not established.** The six excesses are no more spread
than their own noise (Cochran Q = 5.9 on 5 df, p ≈ 0.3), so `pooled` (every
area gets the gate value +0.100) is the headline; `area` uses them at face
value. Beta 0.212 is attenuated by noisy profiles; 0.45 is run as an upper
sensitivity, 0 as none.

Headline (curve cost, pooled, beta 0.212); points = game points per 100
games from one improver-like year (~7 Elo per point near 50%):

| area | stakes, pts/100 | cost/error | vs peers (pp, SD) | gain, log-odds | pts/100 [80%] | P(top) |
|---|---|---|---|---|---|---|
| EG ahead | 8.9 | 0.25 | +1.13, +0.90 | 0.138 | **1.07** [0.77, 1.39] | 0.89 |
| MG winning | 8.6 | 0.22 | −0.61, −0.29 | 0.088 | 0.65 [0.39, 0.88] | 0.07 |
| EG level | 5.0 | 0.20 | +1.64, +1.00 | 0.140 | 0.59 [0.42, 0.77] | 0.02 |
| MG level | 6.3 | 0.16 | +0.44, +0.15 | 0.108 | 0.56 [0.39, 0.73] | 0.01 |
| Opening | 6.9 | 0.15 | −0.45, −0.37 | 0.076 | 0.49 [0.26, 0.70] | 0.01 |
| M2 mate danger | 3.0 | 0.16* | +0.49, +0.24 | 0.110 | 0.28 [0.19, 0.37] | 0.00 |

All six together: 3.6 pts/100 [3.1, 4.2], ~25 Elo.

Rank of EG ahead across the 10-cell grid (cost curve/matched × area/pooled
× beta 0.212/0.45, plus pooled beta 0): **1st in 7, 2nd in 2, 3rd in 1.**
The exceptions: curve/area/0.212 puts Opening first (it gets the panel's
largest excess at face value); matched/area/0.212 orders Opening, MG level,
EG ahead (0.65 / 0.52 / 0.49); matched/pooled/0 has MG winning and EG ahead
tied (medians 0.46 / 0.45, P(top) 0.34 each). Totals range 15–27 Elo.

- **EG ahead** wins on cost per error (highest in both cost measures) plus
  a real gap to peers. Its weak point is the panel itself: improvers'
  raw EG-ahead change was −0.40 pts [−0.90, +0.11] vs controls, not
  established.
- **Opening** only leads when the per-area excess is taken literally; he is
  already better than peers, his errors are almost never repeats (7.4%),
  and the panel's opening gain is entangled with repertoire change. The
  repeat lines in the opening-repeats section remain a cheap patch.
- **MG winning**: high stakes, but he is better than peers and the panel's
  excess there is the smallest; group F already targets it.
- **EG level**: his biggest gap to peers, but fewer moves per game; under
  the matched cost it drops to last or near it.

Caveats. *M2 is provisional: `matedanger.py` was not run (~3.7 h on 2 cores
in this sandbox), so ~5% of moves sit inside the other buckets and the M2
row is 5% of moves × 11.67% × MG level's cost. M2's stakes would need to
roughly triple to change the order. The absolute gains understate: P1
counts only ≥15-point win-chance drops, and improvers' Sep 2026 error rates
are measured against stronger opponents. Use the order, not the Elo. vsopp
rates are M2-removed while stakes are M2-folded; the mismatch is ~5% of
moves.

## Resignations and flags as errors (exploratory, 2026-10-24)

**Not pre-specified.** Justin's question: the move-error work ignores two
non-move ways to lose — resigning too early and flagging. Are they leaks, for
him, his opponents, and the thread 9 panel? **Answer: no. He is the best of
every group on both, and the two together cost him ~2 points per 100 games
against ~39 for move errors (the stakes table above).** One drift worth
watching: his flag rate rose in 2026.

```bash
python3 chess/scripts/resignflag.py OUT 2024H2=h2.pgn Q1-2025=q1.pgn \
  Q2-2025=q2.pgn Q3-2025=q3.pgn Q4-2025=q4.pgn 2026=corpus.pgn \
  CC-2024Q4=cc_2024q4_analyzed.pgn CC-2026=cc_2026febapr_analyzed.pgn \
  --panel chess/data/panel                         # ~25 s, no replay
```

Gate: seven-block subset 5,404 games, 2,619 W / 2,585 L, flag wins 434, flag
losses 150 — passes. Scope: eight blocks, 3+2/5+0, 5,636 games; panel = the
40 test pairs, both months (36,118 panel-player games).

**Classification, and a trap.** Lichess writes `Time forfeit` both for a flag
and for a player who *left* the game and was claimed against. A quarter to a
third of the panel's (and his opponents') time forfeits have ≥ 30 s on the
loser's last clock. So: `flag` = time forfeit with loser's last `[%clk]` < 30 s;
`left` = ≥ 30 s, plus chess.com `won - game abandoned`; `resign` = Lichess
`Normal` decisive non-mate / chess.com `won by resignation`; `mate` = last SAN
ends `#`. Counting raw `Time forfeit` as flags would overstate the panel's
flag rate by ~30%.

**Counterfactual.** "Points forfeited" = the final score of players in the
same state who played on: eval band (player's POV) × own/opponent clock ratio
× game-length band × time control, from ~860k positions across every game in
scope, only positions with ≥ 6 more plies played. For a flag the clock axis
is set to even (what the board scores when the clock is not the problem), so
flag costs are an upper bound. Selection caveat: players who chose to play on
may have had reasons the eval does not show.

Per 100 games:

| | him | his opps | improvers | controls |
|---|---|---|---|---|
| resignations | 28.8 | 27.9 | 25.2 | 26.8 |
| % of resignations better than −5 | **10.1%** | 20.0% | 18.8% | 15.7% |
| pts forfeited, resignations better than −5 | **1.02** | 1.90 | 1.47 | 1.40 |
| left the game (pts) | 0.07 | 0.67 | 0.83 | 0.84 |
| flags (< 30 s) | **2.66** | 6.21 | 7.89 | 5.53 |
| flags from a level-or-better board | 1.17 | 2.84 | 3.74 | 2.47 |
| pts lost to own flags | **1.08** | 2.49 | 3.21 | 2.16 |

- **Resigning: he resigns late.** Median board at resignation −723cp vs
  −661/−665/−682. Early-resignation cost vs his opponents −0.89 pts/100
  [−1.16, −0.60] (same games, game bootstrap); vs panel groups −0.4 to −0.5,
  intervals touching zero. He also loses more games to mate (16.3% vs
  ~12–14%), consistent with playing lost positions out.
- **Resignations from level-or-better boards happen ~1 per 100 games in every
  group** (him 1.07, opps 1.22, improvers 0.96, controls 0.66). Same rate
  everywhere — misclicks, depth-12 misreads, or quitting; not a skill
  signal. He has 24 resignations at ≥ +1 by depth 12; not audited.
- **Flagging: under half anyone else's rate**, and the clock ledger is net
  positive: opponents' flags are worth +2.49 pts/100 to him, his own cost
  1.08. Half his flags come from boards already below −3.
- **2026 drift (post hoc).** Lichess 3+2: flags 2.17 [1.70, 2.67] per 100 in
  2024 H2–2025 → 4.03 [2.73, 5.45] in 2026; at 5+0 (2026 only) 4.86 vs
  opponents' 4.72 in the same games — the edge is gone in that format.
  Opponents' 3+2 rate unchanged (6.29 → 6.62). Worth ~1–2 pts/100.
- **Panel: flagging does not separate improvers.** Improvers flag *more* than
  controls in both months (8.2/7.6 vs 5.9/5.1), and the difference in change
  is −0.12 [−1.41, +1.18]. Improvers cut early resignations (−0.44 pts/100,
  p ~0.03) and leaving games (−0.50, p ~0.00) relative to controls — seven
  metrics, post hoc, small; not a finding.

**What it changes: nothing in the drill queue.** At most, attention to the
clock in 5+0. Resolution: game-level intervals are ±0.3–0.8 pts/100 for him;
anything under ~half a point per 100 games is invisible here, which is also
below anything worth training.

## Open threads

Written to be picked up cold. Read this section plus `features.py`'s docstring
and you have the state; nothing below depends on remembering a conversation.

Setup for any of it:

```bash
pip install chess --break-system-packages
python3 /mnt/skills/user/github-access/scripts/github.py clone justinmorg/justinmorg.github.io
cd /home/claude && for f in justinmorg.github.io/chess/data/*_analyzed.pgn.gz; do
  gunzip -c "$f" > "$(basename "${f%.gz}")"; done
python3 justinmorg.github.io/chess/scripts/features.py \
  2024H2=jamorgan_blitz_2024h2_analyzed.pgn Q1-2025=jamorgan_blitz_2025q1_analyzed.pgn \
  Q2-2025=jamorgan_blitz_2025q2_analyzed.pgn Q3-2025=jamorgan_blitz_2025q3_analyzed.pgn \
  2026=jamorgan_blitz_2026_analyzed.pgn CC-2024Q4=chesscom_justinmorg_2024q4_analyzed.pgn \
  CC-2026=chesscom_justinmorg_2026febapr_analyzed.pgn \
  --tc 180+2,300+0 --user-map CC-2024Q4=justinmorg CC-2026=justinmorg \
  --out /home/claude/features
```

~100–140 s, and it should print **5,404 games / 178,684 own-move rows**. If it
doesn't, stop and find out why before running anything else.

**There are now two valid scopes, and you must know which one you are in.**
The seven-block invocation above is the tripwire the analysis sections below
were built against — keep using it to validate a fresh environment. Adding
`Q4-2025=jamorgan_blitz_2025q4_analyzed.pgn` gives **5,636 games / 186,191
own-move rows**, and the seven old blocks reproduce inside it unchanged
(verified: reached 2,865 / 63.9%; endgame entry 1,073 / 401 / 774 / 1,443; flag
wins 434 of 2,619; all seven per-block hang rates identical — and verified
again 2026-09-18 in a fresh sandbox, both runs, every figure to the digit;
`hanging.py` on the 2026 corpus gave 368 / 290 / 78 first). Q4 is folded into
`longitudinal.py` and `outcomes.py` above; it is **not** folded into
`phases.py`, `material.py`, think-time, `oppmove.py`, `firstdrop.py` or
`forcingtest.py`, which remain seven-block results.

### 1. Opponent's previous move — controlled version — **DONE**

Resolved; see "What the opponent's previous move predicts" above. Numbering is
kept as-is because threads 2 and 3 are cross-referenced by number elsewhere in
this README.

Short version: the capture row split into recaptures (genuinely safe, −2.02 pp
against quiet) and fresh captures (+0.80 pp against quiet); the check row is
not identifiable under these controls; the created-threat row is definitional
and reverses once re-posed within material-hanging positions, with standing
threats **+6.28 pp** worse than newly created ones. Thread 2 is now the
highest-priority open item.

The raw table it started from, kept for the record:

| opponent's previous move | freq | my blunder rate |
|---|---|---|
| check | 8.8% | 7.95% |
| capture | 25.3% | 8.46% |
| pawn_break | 2.3% | 10.44% |
| quiet | 63.6% | 10.16% |
| created a threat | 18.0% | 11.58% |
| did not | 82.0% | 9.09% |

Forcing moves look *safe* and quiet moves look dangerous, which is the reverse
of the intuition. Two confounds have to die first: forcing moves shrink
`n_legal`, and the created-threat row is partly built in, since a standing
threat ≥150 guarantees the material exists to lose.

The prescribed stratum set included `in_check`, which turned out to be
unusable — it is perfectly collinear with the check arm of the exposure. That
is why the check row came back unanswerable rather than answered.

### 2. First major deterioration — **DONE**

Resolved; see "The first major deterioration: level games are decided early"
above. Short version: there is a moment — median fullmove 16, 59% of permanent
first drops in moves 13–25 at npm ≥ 13, and the permanent share is 55–57% in
all seven blocks. But conditional on move number, hazard is highest at *full*
material and declines as pieces come off, so the npm 19–13 prediction was a
composition effect — the `material.py` crossing deficit was the hot zone seen
through a material lens. Mechanism: 70% of permanent hot-zone drops involve no
hanging material, 71% follow a quiet opponent move, and they get *more* time
than baseline (median 8s vs 6s, only 13% snap moves) — judgment failures on
considered moves. The manual-review question (thread 3) is now the
highest-priority open item, re-pointed at these positions.

The original spec, kept for the record:

A groupby on `moves.csv.gz`, no new data. Per game, first ply where
`drop_cp >= 100 / 200 / 300`; temporary vs permanent from whether `cp_before`
recovers within N later own moves. Deliberately not a stored column — the
thresholds and recovery window are the thing being chosen.

Most useful against the `even` bucket in `games.csv`, which currently has no
error-timing profile at all despite being 529 games scoring 40.5%.

**`material.py` sharpened this considerably.** The level-position deficit
against comparable games is concentrated at npm 19–13 (−2.5 to −4.3) and is
gone by npm 11. So the prediction is specific: in games level in the early
middlegame, the first major deterioration should cluster in that material band.
If it does, "loses the thread in the early middlegame" is the mechanism and the
drill target follows. If the first drop is spread evenly across material, the
deficit is not about a moment and the framing needs rethinking. Either answer is
worth having, and it is still a groupby on data already in hand.

### 3. Manual review — re-pointed at the hot zone

The only item that ends in a training change rather than another table, and
**now the highest-priority open item**. Thread 2 relocated the target: the
review set is no longer level endgames but the 633 permanent hot-zone first
drops — quiet, piece-heavy, level positions at moves 13–25 where the game was
decided on a considered move. `firstdrop.py`'s output identifies them by
`(gid, ply)`. The question a human review answers is the one no groupby can:
bad plans, wrong pawn breaks, drifting pieces, or tactics two moves deep?

The top 40 are now on the drill page as **group R** with a per-position
reflection box and JSON export — see "Group R: the reflection set" above. The
working form of this thread is: write notes there, export, read the batch
together for the pattern.

**All 40 notes done (Aug 2026) — this thread's data collection is complete.**
See "All 40 group R notes: what the batch says" above for the full reading.

The first nine generated a hypothesis that `forcingtest.py` then split into a
null and a large effect — see "The forcing layer" above. Worth noting how that
went: the notes' most *vivid* content ("I never saw the hanging queen") was the
half that tested null, and the half stated more flatly ("I didn't detect any
threats here") was the half that held. The full batch made that lesson sharper
rather than weaker — ~30% of the 40 notes centre on a missed own resource,
which is the H1 claim that tests null at p = 0.93. Introspective salience is
not evidence of frequency; the notes are valuable as a hypothesis source, and
every hypothesis they raise gets tested against a matched control before it
counts.

**What remains of this thread is testing, not collecting.** Two hypotheses came
out of the batch: pawn moves versus piece moves (a groupby on existing columns,
needs pre-specification and a held-out check) and planlessness as the mechanism
behind positional decay (not currently measurable — thread 6's design problem).
The quiet-punishment residual now has a *description* from the notes but no
test. Writing more R cards is not the bottleneck; the top-40 selection is
already the tail of the distribution and more of the same would not change
what the batch supports.

The original endgame framing, kept for the record. **Its priority had already
dropped since `material.py`.** The 42.7% over 774 games is real,
but the material curve shows that is roughly *par* for games still alive at that
material level — the level-position deficit against comparable games has closed
to ~0 by npm 11. The 42.7% looks alarming next to 50%, and next to the right
benchmark it is unremarkable. Level endgame technique is no longer the strongest
evidence-backed item; thread 2 is.

Still worth doing eventually, and the one-to-three-pawn edge at 53.2% over 401
games remains a separate and better-motivated target, since converting a small
edge is not the same skill as holding equality.

Pull 30–50 from `games.csv` where `eg_entry_cp` is in [−100, +100], play through
them, and look for the human pattern. Not automatable, which is why it keeps
slipping.

### 4. Cheap groupbys, no new instrument

Columns exist and are unused: `queens_on` (with the controls the queen question
needs — phase, eval, complexity, material, clock), the complexity block as
covariates rather than findings, and game-trajectory typologies. Low expected
value individually; each is minutes of work.

### 5. Middle of the spend curve

`multipv.py` covers only ≤2s and ≥8s. The 2–8s band, ~1,000 positions and
~25 min at depth 16, would fill in the curve. **Motivation is weak now** — it
was going to test a bimodality prediction that died with the interaction. Do it
only if some other question needs the middle.

### 6. A real difficulty instrument

The open question the corpus cannot currently answer: think time may be a
*marker* of not having seen the threat rather than a cause of failing to handle
it. `n_within_100` measures solution narrowness, which is not the same thing —
a forced recapture is maximally narrow and trivially easy.

Capturing human difficulty needs a different annotation, not more depth:
whether the saving move is a capture or a quiet retreat, whether the threat is
one or two moves deep, whether the correct reply is forward or backward. That's
a design problem first. Don't start it by running an engine.

### 7. Does severity skew fast? — open, cheap, and to be handled carefully

Thirteen group R notes in, several of the *costliest* drops were 1–3 second
moves ("this one was just me moving too fast"), against a hot-zone median of 8s
and only 13% at ≤2s. Possible that severity and spend run opposite to
frequency: most hot-zone errors are considered moves, but the worst ones are
snap moves. Testable with one groupby — `wp_error` against `spend` within the
hot-zone set, game-level resampling for CIs.

**Handle with the same caution as the rest of the think-time material.** The
spend/error gradient is confounded by difficulty in both directions, and
nothing here would license "move slower" any more than the earlier result
licensed "move faster." At most this identifies a subset, not a remedy. n is
also small: 13 notes, a handful of fast ones.

### 8. Does leaving book early predict anything? — **DONE, null**

**Resolved Aug 2026. Channel A was run and is null; channel B was already dead
on a power calculation.** See "Leaving book early does not produce a worse
position" above for the result, and `thread8a_prespec.md` for the rule as it
was written beforehand.

Short version: within-family Spearman on 781 held-out games gives O1 (eval@12)
rho = −0.056 at **p = 0.14**, O2 p = 0.84, O3 p = 0.023 — nothing clears the
pre-specified 0.01, so there is not even a flag. **Resolution is 80cp, not the
45cp this section originally published** (that figure was for all 1,772
full-window games; the held-out design scores 938). All three point estimates
lean opposite to the hypothesis, which rules out a real benefit hiding just
under the floor. Thread 8 is closed; the corrected scoping below is kept for
the record.

The original spec, kept for the record:

`openings.py` produces a per-game book depth: consecutive own moves from move 1
that are book moves. Nothing has been done with it. The question splits into two
channels, and **they are not equally viable** — the clock channel was the
obvious one and is the one that cannot be run.

**Channel B, clock — not testable at this corpus size. Do not attempt it.**
The appealing version was "does a 3.8s hole at move 4 still exist at move 30."
It does not survive a power calculation. Own clock at move 30 in the largest
held-out cell (Black vs 1.e4 at 300+0, May–Aug 2026) has **sd 41.5s across 129
games**, and only about half of games reach move 30 at all. Splitting that cell
by book depth gives ~65 per group, which detects a difference of **~25s** at 80%
power and alpha 0.01. Pooling all families within 300+0 gets ~225 per group and
detects **~15s**.

The predicted effect is **3–4 seconds**: the measured book gap is 1.15s per
move (2.53 out of book against 1.38 in it), over the two or three extra
out-of-book moves that separate a shallow game from a deep one. So the test is
underpowered by a factor of four to eight against its own hypothesis, and
detecting 3.5s at sd 46 would need roughly **4,000 games per group** — an order
of magnitude beyond the corpus, and beyond what any realistic number of new
batches would supply.

More to the point, **the quantity of interest is already measured directly**.
Seconds spent on out-of-book moves is observed at the source, per move, with no
inference required. Asking whether it is still visible twenty moves later is
asking whether a small measured quantity survives being swamped by the variance
of everything that happens in between. It will not, and it does not need to:
the cost is the 3.76s at the London move-4 tabiya, not some echo of it at move
30. Record the direct figure; do not chase the downstream one.

**Channel A, evaluation — viable, cheap, and expected null.** Does leaving book
early produce a worse position? Outcomes: eval after own move 12, share of
games at ≤−100cp there, whether a ≥+200 middlegame is reached. All three are
already columns in `features.py`'s `games.csv`.

Resolution, from all **1,772** games in the window, every one of which is
annotated — 29 from the Q3 2025 slice (which runs to 2025-09-30), 232 from Q4
2025, 1,511 from the 2026 corpus. 1,643 of them carry a usable eval at own
move 12, which has **sd 265cp**:

*Corrected Aug 2026.* The first version of this thread claimed channel A was
limited to "the Q4 2025 slice plus the 2026 corpus" and called the raw 2025
file "a real limitation" for it. Both were wrong: the Q3 slice covers the
window's opening month, and the README already states that the raw file is
fully covered by slices. The error came from reaching for the raw file because
the *clock* analysis had used it, and not re-checking whether the eval analysis
needed to. Nothing downstream moves — n goes 1,616 → 1,643, sd 264 → 265, and
the resolution table below is unchanged to the digit.

| games per group | detectable at |
|---|---|
| 200 | 90cp |
| 400 | 64cp |
| 800 | 45cp |

Pooled, this resolves 45cp. Within family — which is the version that actually
answers the question, see below — the larger families give 200–400 per group
and resolve 64–90cp. That is a real but coarse instrument: it would catch
"unprepared openings produce materially worse positions" and would miss
anything subtler.

**Controls.** Opponent Elo and colour. The one that matters is **opening
family**: book depth is close to determined by the opponent's choice, so a raw
correlation would mostly measure which openings are easy to face rather than
anything about preparation. The comparison has to be shallow-vs-deep *inside*
`1.d4 d5`, inside the Advance Caro, and so on. That control is what costs the
power in the table above, and it is not optional.

`TimeControl` need not be split for channel A — eval at move 12 is inside the
window the README verifies as poolable, and the format split only binds on
clock-dependent quantities past move 25.

**Held-out design, and why.** Book status is defined partly *by* time: a node
needs mean spend under 3.0s to qualify. Regressing a time-derived predictor on
a time-derived outcome is circular, and the bias runs in exactly the direction
the hypothesis predicts. With ≥25 reps per node any one game's contribution to
its own node's classification is small, but small is not zero. So **build the
node table on Sep 2025–Apr 2026 and score games from May–Aug 2026 only.** This
matters much less for channel A than it would have for channel B — eval is not
time-derived, so the circularity is second-order there — but the corpus has
three retracted findings and a held-out split is cheap.

**Pre-specified decision rule.** Channel A, stratified permutation test by
family, game-level resampling, p<0.01 given three outcome columns. **Honest
prior: null.** Every opening-phase test in this README has come back null, eval
at move 12 is fine, and the gaps `openings.py` found cost seconds rather than
centipawns. State the detectable-at figure with the result whichever way it
lands, the way the chess.com diversity test did — a null is worth nothing
without its resolution attached.

### 9. A player panel from the Lichess open database — **DONE (H-all)**

Resolved 2026-10-23; see "How improvers improved" above. The original
spec is kept below for the record.

Goal, in Justin's words: not differences between players but **change over
time** — among players in his range who improved meaningfully over a year, did
they improve everything at once, keep improving their best area, or patch their
weaknesses? Secondary: a wider-Elo reference (1150–1750) for the bucket rates.

**Access, verified 2026-10-23.** `lichess.org/api/user/...` answers, but **game
export no longer works anonymously from the sandbox**: `/api/games/user/<name>`
returns 404 and `/game/export/<id>` redirects to `/signup`. This also breaks
step 2 of the update procedure above — the next corpus batch will need Justin
to download his own games, or a token. (2026-12-18: the same URL works in
Justin's signed-in Chrome, via Claude in Chrome; it saves a PGN to Downloads.)
The open database works:
`https://database.lichess.org/standard/lichess_db_standard_rated_YYYY-MM.pgn.zst`
(2026-08 is 30.1 GB) streams at ~11 MB/s, so ~45 min per pass per month.
`pip install zstandard --break-system-packages` (or `zstd` if present). Never
write the decompressed month to disk — stream, filter, keep only what is needed.

**Design (agreed in outline, not pre-specified yet):**

1. *Index pass*, Sep 2025 and Sep 2026 separately: stream, parse headers only,
   write one compact row per rated 3+2/5+0 game (players, ratings, tc, date,
   result, game id). Small enough to keep for every player; this is the "hold a
   larger set" layer. Do not keep move text in this pass.
2. *Select the panel* from the joined indexes: players with ~150+ qualifying
   games in **both** months, Sep 2025 mean rating in 1150–1750. Improvers =
   large gain in monthly mean rating (threshold to be fixed in the pre-spec,
   e.g. >= +150); controls = players matched on Sep 2025 rating who stayed
   flat. The control is not optional: a year of play, rating-pool drift and
   regression to the mean all move numbers without anyone improving.
3. *Extract pass*: stream both months again, keep full game text for panel
   players only, usernames replaced by anonymous ids (the repo is publicly
   served). Commit compressed, chunked under GitHub's 100 MB file limit.
4. *Annotate incrementally* with `annot_inc.py` (resumable; overwrite server
   evals per the depth-12 rule) and run `features.py` / `matedanger.py` /
   bucket rates per player-month. Engine time is the bottleneck: ~5–6 min per
   player-month on 2 cores, so ~25 players a session; commit progress often.
5. *Pre-specify before annotating*: the three hypotheses as per-player
   comparisons of the Sep 2025 -> Sep 2026 bucket-rate change against the
   player's own Sep 2025 profile (best bucket / worst bucket / all), improvers
   vs controls.

Known hazards: selection on month-level rating partly selects on luck (use the
monthly mean, a large threshold, and the control group); heavy players are
over-represented by the games-per-month requirement; bucket rates per player-
month are ~+-2 pts at 150–300 games, so per-player claims are weak and the
analysis should be about the groups.

### Do not re-chase

- **Block heterogeneity in the level-endgame score.** Pre-specified, null:
  seven-block spread p = 0.70, Lichess-only p = 0.92, Q4 held out at p = 0.65.
  Resolution is coarse (a single block would have to be off by ~30 pp), so
  this rules out a large block effect only — but the metric is conditioned on
  reaching a level endgame, and Q4 shows how strongly composition drives who
  gets there (42.9% vs 23.4% entering at move 13), so a block difference here
  would not be a technique finding anyway. If it is ever re-tested, weight by
  n or drop blocks under ~50 games; do not re-run this design.
- **Pawn moves being more dangerous than piece moves.** Pre-specified, null:
  standardized +0.40 pp on a ~9.5% base at p = 0.12 over 106,237 rows, and the
  exploratory hot-zone cut is +0.11 pp. Note the raw comparison runs the *other*
  way (pawn 9.44% vs piece 9.61%), so an uncontrolled version of this would
  read as "pawn moves are safer" and be equally wrong. Fifth notes-derived
  hypothesis to test null or reverse.
- **Book depth predicting position quality.** Pre-specified, held-out, null:
  eval@12 rho = −0.056 at p = 0.14, and all three outcomes lean *opposite* to
  the hypothesis. Resolution 80cp, so effects smaller than that are untested —
  but a real benefit would have leaned the right way. The Englund sub-result
  (`Black vs 1.d4`, +46 shallow vs −53 deep) is post-hoc, one family of five,
  inside a null pooled test, and is not a finding.
- **H1, missed own forcing moves.** Blunder positions contain no more available
  captures/checks than matched controls (28% vs 28%, p = 0.93), and in controls
  where the best move was forcing he played it 87% of the time. The mirror
  claim (H2) is the real one. If a future reflection note says "I never saw
  that capture" — and they will, it's the most memorable kind of miss — that
  intuition has already been tested against controls and lost.
- **Severity skewing fast inside the hot zone.** Pre-specified test failed:
  T1 non-monotone, T2 null at p = 0.31. A post-hoc lean survives (+0.041
  standardized, p = 0.008) and is logged in the thread 7 section as a flag, not
  a finding. Do not re-run without a held-out block.
- **Fast opponents being better prepared** (the preparation explanation for the
  C2 clock result). Eval at move 12 is flat across opponent pace terciles.
- **The standing-threat and first-drop findings being one event.** Tested
  directly: 2.2% move-level overlap, odds ratio 1.30 [0.95, 1.75] at p = 0.12
  exposure-matched, and B still costs 4.9 pp in games that already have an A.
  They are separate failure modes whose loss budgets add. See "Three failure
  modes, not one".
- The gap-by-difficulty interaction. Held out at p = 0.47. Third instance of
  monotone-ordering-plus-mechanism-plus-no-replication.
- The June 2025 hanging-material dip, and the Q1→Q3 drop.
- **The Jan/Feb 2026 rating peak.** 1508 on 2026-02-06 was then the all-time high and
  came off a visible win run, but the selection-aware test is null on every
  quality metric (primary p = 0.55), the streak itself is p = 0.08–0.17, and
  W1 beat its Elo expectation by exactly 1.0 SE. Resolution ~3cp per move on
  accuracy; the hanging-material arm was underpowered at 661 eligible moves, so
  *that* arm alone could be worth re-running if a future excursion is longer.
  Do not re-open it on the same window.
- The moves 13–25 apparent improvement.
- The chess.com `hung it myself` difference — open, but not cheaply resolvable;
  see that section for what it would actually take.

### Declined on purpose

LLM classification of error types (step 10 of the source outline) was
considered and rejected: it adds a measurement instrument with unknown error
rate to a project whose main asset is that its numbers survive re-testing. If
it's ever wanted, it needs a hand-labelled validation subset built first.

## Clock value and long thinks (2026-11-25, exploratory, not pre-registered)

Asked for by Justin after the F result. Full write-up:
`chess/notes/2026-11-25-clock-model-and-long-thinks.md`. Scripts:
`chess/scripts/clockmodel.py`, `chess/scripts/longthink/`.

- **Clock model (3+2).** Expected score from engine win% and both clocks,
  fitted on the six settled blocks and held out on the F block. Adding the
  clocks lowers held-out Brier from 0.1680 to 0.1622. Example: engine 80%,
  you 10s against opponent 2:30 → about **39%**; level clocks at 1:00 →
  72%. A 30s think costs about 8 points of expected score from 1:00, 4 from
  1:30 and 2 from 2:30. It breaks even only if the move gains about 9, 6 and
  3–4 engine-win points respectively. Predictive, not causal; it likely
  overstates the true clock cost.
- **What long thinks (≥ 15s, 3+2, 2026 + F) are spent on.** 4+ fine moves
  43%, 2–3 good moves 31%, already lost 9.5%, winning with several moves that
  keep it 9%, only move (puzzle) 7%. Long thinks at moves ≤ 15 with 4+
  fine moves are **20% of all long thinks** (mean 22s, with 141s left).
  Justin's hypothesis 1 (spending fresh-out-of-prep clock where many moves
  are fine) is the largest single bucket. Hypothesis 2 (already lost) is
  real but smaller, and less common than among quick moves (20%).
- **Per game (F block, move 15+):** about 11 points of expected score go to
  clock against about 75 to the board. The board still dominates about 7:1.

## Errors by observable state, and how visible they are (2026-11-25, exploratory, not pre-registered)

Full write-up: `chess/notes/2026-11-25-material-segments-and-visibility.md`.
Scripts: `chess/scripts/visibility/`. Engine outputs: `data/vis_playouts.jsonl.gz`,
`data/vis_deep16.jsonl.gz`.

- **Clock-aware error** = board part of the change in `clockmodel.py`-style
  expected score (refitted move 8+), >= 10 points. Lichess 3+2, 4,605 games.
- **Lost games:** 36% of error cost comes while materially ahead (up 1–2 pawns
  is 12.5% of moves but 25% of cost, 21 errors/100 moves vs 13 when even);
  queens on is 57% of moves and 72% of cost. Clock imbalance barely matters
  (9–14 errors/100 across clock states).
- **Visibility (paired engine playouts, placebo-checked):** 24% of errors lose
  material or get mated within 3 moves (41% of lost-game cost); 12% miss a
  material win available within 3 moves; the rest (~2/3) give no material
  signal within 3 moves.
- **Mechanism of quick material losses** (Part 4 of the note): the same mix
  at every material state — no defender 35%, cheaper attacker 10%, more
  attackers than defenders 10%, discovered attack 5%, fork 4%, other 35%.
  Being ahead changes the rate, not the type.
- **After opponent mistakes:** give-back 35% when nothing is grab-able vs 18%
  when material is (depth-16 confirmed). **After own mistakes:** next-move
  error rate 1.5–2x expected whether or not the mistake was visible.

## What a hang flag actually is (2026-11-25, exploratory, not pre-registered)

Full write-up: `chess/notes/2026-11-25-hang-anatomy.md`. Scripts:
`chess/scripts/hanganatomy/`. Outputs: `data/hanganatomy_d18.jsonl.gz`,
`data/hanganatomy.csv.gz`. Not a re-test of F.

- All 689 floored hits (0.05, seven Lichess blocks, tripwire exact), depth 18,
  6-ply material horizon. **hang 54%** (flagged capture real, ≥ 2 pawns lost),
  other material loss 10%, missed a material win without losing any 13%,
  eval-only 17%, not an error at depth 18 6%. Large hits (wp_error ≥ 0.20)
  are 86% real losses; 0.05–0.10 hits only 25%.
- Real hangs: standing threat 63%, moved piece en prise 14%, defender moved /
  line opened 12%, losing trade 10%. 60% leave a sustained deficit (score
  0.16 when they do, 0.68 when they don't); opponents take the flagged piece
  at once 64% of the time.
- Missed wins are seldom a free piece (13 of 88), and half follow an opponent
  mistake. Spend is 7–9s median in every class.
- Side check: of the known opening repeats only Englund 2.Nf3 …Nc6 is still
  live (7 of 8 in TREAT).

## Endgame truth check and time map (2026-11-25, exploratory, not pre-registered)

Full write-up: `chess/notes/2026-11-25-endgame-truth-and-time.md`. Scripts:
`chess/scripts/egtruth/`. Outputs: `data/egtruth_tb.jsonl.gz` (7-man
tablebase, 17,797 positions), `data/egtruth_eng_close.jsonl.gz` (SF17.1 150k
nodes MultiPV 4, 38,466 close > 7-man plies), `data/egtruth_verify_d20.jsonl.gz`.
Plateau + TREAT blocks, both sides' moves, 3+2 / 5+0.

- **≤ 7 men: no gap vs opponents.** Win let go 4.2% vs 4.8% of moves (−0.6
  [−1.8, +0.6]); draw lost 9.1% vs 10.0%; first TB win converted 76.5% vs
  80.2% (interval covers 0).
- **Close > 7-man endgames: gap confirmed** with the deeper engine, 12.2% vs
  10.3% (+1.9 [+1.3, +2.5]), TREAT +2.0 [+0.7, +3.3]; widest in rook,
  minor-piece and queen endings, pawn moves, passed pawns. Depth-20 sample
  confirms 90% of errors, equally for both sides.
- **Time does not track difficulty** for either player (median 2–3 s whether
  1 or 4+ moves are fine). Of 435 excess errors, 225 are in positions where 4+
  moves were fine; at ≤ 20 s own clock those run 11.0% vs 5.4% (+5.6 [+3.3,
  +8.0]). Clock-matched, not position-matched.
- Depth 12 in small endgames: 83% of flags are real TB errors, catches 94%.
- Decks `eg_tm`, `eg_om`, `eg_tb` on chess-study, built by
  `scripts/build_study_egtruth.py` from `analyze.py`'s tables, own caches in
  `chess/study/*_egtruth.json` (not pruned by `build_study_endgames.py`).

## Trades from materially level positions (2026-11-25, exploratory, not pre-registered)

Parked idea 3, picked up the same day. Full write-up:
`chess/notes/2026-11-25-trades-from-level.md`. Scripts: `chess/scripts/trades/`
(`extract.py` → `deep.py` → `analyze.py`). Outputs: `data/trades.csv.gz`,
`data/trades_d18.jsonl.gz`.

- Decision point = level material (P1 N3 B3 R5 Q9), not in check, an even
  piece trade available (same value class, SEE 0, recapture exists). 30,177
  points, 5,098 games, plateau + F, both sides. Error = win-prob lost >= 0.05
  at depth 12; band-standardized; opponents as benchmark; game bootstrap.
- **Even eval: trading is safe** for both (his trades 13.9% vs his declines
  39.5%; opp 15.1 / 37.4).
- **Clearly better (>= +150), material level: his trades 40.4% vs opp 31.8%,
  +8.7 [+1.9, +15.6]; no safer than his declines (43.2%).** Depth-18 re-check
  (1,624 trades): 41% vs 26%, +14.9 [+4.6, +25.0]. Minor-piece trades; London
  widest. Caro Advance after move 12 +11.5 [+2.0, +20.8] (he is usually better
  there); Caro Exchange no gap; Caro opening trades fine.
- Low clock (<= 20 s): trading does not detectably change errors over the next
  10 moves (+2.5 per 100 [-3.0, +8.0], 103 games).
- Decks `tr_lessons`, `tr_keep` on chess-study (group "When to trade"), built
  by `scripts/build_study_trades.py`, cache `study/engine_cache_trades.json`.
  `tr_keep` asks who is better first and never states it (mix: 22 you better,
  8 even, 6 them; keep is the answer on 14 of 36).
- **Rule for all future decks (Justin, 2026-11-25):** on a materially level
  position, never reveal the evaluation before the answer. Judging who is
  better at level material is the skill being trained. (Existing decks checked:
  only `eg_tb` states the result up front — tablebase endings where the result
  is the premise of a find-the-only-move drill; left as is.)

## Caro-Kann by variety (2026-11-26, exploratory, not pre-registered)

Parked idea 1, picked up the same day it was parked. Full write-up:
`chess/notes/2026-11-26-caro-varieties.md`. Scripts: `chess/scripts/caro/`
(`classify.py` -> `analyze.py` -> `movetypes.py` -> `breaks.py` / `setups.py` /
`kside.py` / `kingzone.py`; `select_moments.py` for the deck). Benchmark: the
thread-9 panel's own Caro games as Black (15 players, 681 games).

- 1,871 Caro games (Lichess 3+2/5+0, all blocks + pending). Advance 532 (49%),
  Exchange 483 + 99 without d4 (51% / 53%), 4.Nxe4 Nf6 141 (46%; he never
  plays 4...Bf5), 2.Bc4 187, Panov 50 (44%).
- **P1 rate at or below the panel in every main variety** (moves 13-30:
  Advance 8.4 vs 9.8, Exchange 8.5 vs 10.4 per 100 moves).
- Weak spots: 4.Nxe4 Nf6 (wp 44 -> 39 from move 10 to 25; opening P1 5.5 vs
  3.3-4.0); Exchange with White c3 (137 games 45%, wp 45 -> 37) vs Nc3 (379,
  52%), same opponent rating, same per-move loss (so White plays the c3 set-up
  better); Advance 4.dxc5 (30 games 42%, wp12 38; small n).
- Kingside pawn moves: 12.3% P1 vs 7.1% other moves; panel 11.9% vs 8.0%, same
  frequency — opening property, not his gap. 40% of his P1s are answered at
  his king; panel 36-39%. Single moves above panel on small panel n: Advance
  ...f6 22% vs 12.5% (n 40), ...g5 26% vs 6% (16); Exchange ...f6 22% vs 0%
  (16), ...Nf5 23% vs 6% (53). Advance ...d4 26% and Exchange ...e5 27% are
  matched by the panel (23%, 25%).
- Light bishop for knight by move 12 is not costly (Exchange 54% traded vs 47%
  kept; Advance 49% both).
- Decks `caro_lessons` (5), `caro_which` (24), `caro_moves` (36) on
  chess-study, group "Caro-Kann by variety", built by
  `scripts/build_study_caro.py` (in `build_study.py --all`), caches
  `study/engine_cache_caro.json`, `study/caro_moments.json`; offline rebuild
  byte-identical.

## Review your own games (2026-11-26, study build, no test)

Parked idea 2, picked up 2026-11-26: teach a repeatable after-game review on
recent losses. Group "Review your own games" on chess-study, first on the hub.
Scripts: `chess/scripts/review/` (`evaluate.py` -> `deep.py`; `keys.py`
shared), builder `chess/scripts/build_study_review.py` (in
`build_study.py --all`; offline rebuild byte-identical). Caches:
`chess/study/review_pick.json` (the 30 games), `chess/study/review_engine.json`
(SF16 depth 16 every position; depth 20 MultiPV 4 before and depth 20 after
each deciding move).

- Games: the 30 most recent F-block losses (2026-11-22 -> 11-25, all 3+2 in
  practice) by UTCDate+UTCTime, skipping any game id used by another
  chess-study deck. Losses only by design (post-block plan item 4).
- Turning point (`keys.py`, fixed before reading cards): Lichess win-chance
  curve; the first own move, from the move that left the last >= 40% position
  onward, costing >= 15 points while >= 15% remained; fallback the costliest
  such move. `also` = other own moves costing >= 20 (told "a real mistake,
  but not the one"). Still >= 40% at the end -> key 0 ("No move lost it").
- Kind (depth-20 lines, P1 N3 B3 R5 Q9): mate in the reply line; material
  (their 6-ply line leaves him >= 2 worse than before and than his best
  line); missed (he had mate, or his 7-ply best line wins >= 2 the played
  line does not); else position. scanlib `delta` cause class added when the
  reply's first move is one of its hangs.
- Result over the 30 (descriptive, small n): 28 with a deciding move -
  material 14, mate 6, position 6, missed 2; 1 flag loss at 90%; 1 resigned
  at 49% (`zuLdc3S2`, after ...Re1+ with legal replies; kept as a card).
  Turning point median move 21.5 (11-43), none in an endgame by npm <= 13;
  clock before the move median 2:02.5, none under 0:30; spent median 7.5s
  vs 4.0s on all own moves from move 10. 14 of 28 had been >= 70% earlier.
  Same shape as the hang anatomy: forcing replies after his move, with time.
- Decks: `review_lessons` (RVL, 5: why, five steps, four kinds, the 30-game
  summary computed at build time, doing it on Lichess); `review_games` (RV,
  30, newest first): verify (gut call, unscored, stored in `verify`) -> game
  -> choice (kind) -> move (accepted: depth-20 MultiPV within 50cp of best,
  >= 10 points better than the played move, never the played move) -> show
  (best line, one-line note, the question for next time). Key-0 cards:
  verify -> game -> show.
- Page change: new step type `game` in `chess-study/index.html` (step
  through a whole game, move list, both clocks, "This move lost it" on own
  moves only, optional "none" button; scored like other asked steps).
  Schema and validation in `studycards.py` (SAN and FEN of every ply checked).
  Evals are never shown during the game step.
- Review log (2026-11-26, added on request): `#/log` on chess-study, linked
  at the top of the hub. One entry per real loss he reviews: gut call (6
  options incl. "not sure"), turning-point kind (the 4 kinds + "no move lost
  it"), optional move, clock, link, note, date. localStorage key
  `study.reviewlog.v1` (test mode `study.test.log.v1`), included as
  `reviewlog` in the hub's "Copy my results as JSON" export. Shows weekly
  counts (Monday weeks, last 6) and gut-call hit rate ("not sure" excluded).
  Delete is two-tap, no browser dialogs. The RVL-lichess card points to it.

## Winning chances lost per move (2026-12-18)

Full write-up: `chess/notes/2026-12-18-winning-chances-lost.md`. Scripts:
`chess/scripts/wploss/`. Data: `data/postf/` (175 post-block games to 2026-12-22, **not** in
the settled corpus; figures below use the first 146 unless dated later). Exploratory except where the note says otherwise.

- **Since Nov 7 (340 games) vs the plateau (Apr 2025 - Sep 2 2026):** own loss
  3.49 vs 3.91 points of win chance per move (p < 0.0001), but opponents' fell
  too (3.51 vs 3.85). Gap adjusted for opponent rating: -0.14, p = 0.045.
  Probable improvement, size uncertain, cause unknown.
- **Not explained by easier positions** on the measure tried (`demand.py`).
- **Tiers (panel):** 4.5 in the 1100s-1200s, 4.2 in the 1400s, 4.0 in the
  1600s, 3.6 in the 1800s; -0.13 per 100 points. Not convertible to a rating:
  Justin and his opponents both read low for theirs.
- **Why opponents erred less too:** rating about 0.10 of 0.34, fewer chances to
  miss about 0.07, rest unexplained. No rating deflation between Sep 2025 and
  Sep 2026 at a fixed rating (panel, 0.00 +/- 0.04).
- **Clock flag (post hoc):** 3+2 clock at move 25 is 92s since Nov 7 against
  78s in the plateau; opponents flat at 93s.
- **Clock and errors (panel):** little effect until about 30s left, then +0.6
  to +1.2 points per move in 3+2; Justin's own rise looks steeper. A clock lead
  barely moves error rates but goes with large score differences. Clock use
  covers about 0.1 of his own 0.47 fall and little or none of the opponents'
  0.35: the panel habit test is null (note, sections 9-11).
- **What changed in his play (note, section 12):** fewer plain judgement
  errors, better quick moves, better handling of +3 positions. Not fewer
  hangs. **Unchanged: judgement errors at +1 to +3, 6.8 per 100 moves**, the
  clearest next target.
- **Timing (note, sections 13-14):** he sped up around Nov 5 (80% interval
  Oct 29 - Nov 14); accuracy moved later, weakly dated to Dec 4. Equally fast
  in May - Aug 2026 with no gain, so speed is not the cause. No Caro-specific
  gain since the Caro cards, on only 45 games.
- **The raw gap to opponents is not a progress measure**; matchmaking pins it
  near zero. Use the adjusted gap.
- **Opponents since Dec 8 (146 games to 2026-12-22): stronger, not weaker.**
  Loss 3.27 vs 3.85 in the plateau, own loss 3.21 vs 3.91 (note, section 15).
- **No test is pending.** The 300- and 600-game tests once listed here were
  never approved by Justin and were withdrawn 2026-12-22. New games can be
  looked at any time. Do not add a formal test without his explicit approval.

## After the treatment block: plans, not tests (2026-10-26)

**Nothing here starts until the 900-game group F block is finished and
scored.** The protocol stays frozen until then. Recorded so the ideas
survive between sessions; none of this is pre-specified, and Justin has said
he does **not** want another formal test after F. These are things to do
on a hunch, with the corpus used only to point them.

### Where time goes, in Justin's words and with the evidence pointer

1. **Endgame study — strongest case.** Converting winning endgames ranks
   first in "Where study time should pay off" (1st in 7 of 10 grid cells);
   he errs more than same-rated opponents in EG ahead (+1.1 pp) and EG level
   (+1.6 pp), not explained by the clock; entering an endgame +1 to +3 scores
   53.2%. Zero prior endgame study, so early hours should be cheap gains.
   Caveat: panel improvers barely improved endgames — this is his gap, not how
   climbers typically climb. Emphasis: practical conversion (rook endings,
   king activity), not theory.
2. **Opening patch as Black — one evening, not an investment.** Colour is a
   null (see "Colour, repertoire, and the Englund"). But the confirmed repeat
   lines in "Opening errors are almost never repeats" are mostly Black
   (Englund 2.Nf3 Nc6; …Qe7/…Qb4+; Panov …Bf5; Advance …Bg4/…Bh5), plus no
   settled reply to 1.c4/1.e3/1.b3 etc. (~70 games/yr, book depth 0) and the
   London 4th-move tabiya as White. Deeper Caro understanding (no edge vs
   peers, unlike the London) is a separate, slower project.
3. **Slower games — supplement, for rehearsal rather than clock.** Hang-moves
   already get *more* time (median 8s vs 6s), so more clock alone is not the
   fix. Justin's point, and it stands: a full checks → captures → threats
   pass does not fit in 3+2, and a 2s gap is no room to do it. The value of
   slower games is rehearsing the scan until it compresses, and room to form
   plans (group R §4, planlessness before the committal quiet move). Transfer
   to 3+2 is the open risk.
4. **Own-game review — the long-term habit.** Keep it light: losses only;
   find the turning point before the engine; save positions where the
   engine's answer still makes no sense (the group R §5 category — those are
   understanding gaps, not scanning ones); review endgames by default. Must
   not become another data project.
5. **Videos with heavy rewatching (5–15×), speedruns — the delivery method.**
   The chessbrah London binge (incl. rewatch) coincides with his London error
   rate dropping to its permanent level (viewing-history section; confounded,
   not a finding). Speedruns repeat ideas in real blitz positions, matching
   how he says he learns; rewatching should address "Danya is too fast".
   Point it at endgames rather than openings.

Combined plan as discussed: endgame videos with rewatching as the core, light
review as the habit, the opening patch once, slower games when time allows.
Thread 9 found improvers got better broadly (~10% fewer errors in all six
areas), which argues for a mix over one target.

**10-minute windows.** Justin likes blitz and plays in ~10-minute slots. After
the block, some of those slots go to a video, a review, or the scan exercises
below instead of one more game. Rationale: the hang rate has been flat for two
years of blitz, so more games alone are not building the scan.

### "Threats", defined — Justin flagged he isn't sure how to check for them

A threat is a non-forcing move that sets up a check or capture next move.
Practical question: **"If my opponent moved twice in a row, what would they
do?"** Two kinds: *new* (the last move created an attack) and *stale* (an
attack that has stood for several moves and stopped being seen — "Old threats
are the dangerous ones"). For his own safety the version that matters most is
the position *after* his candidate move: what are their checks and captures
there (H2, the dominant group R pattern).

### Group S (proposed): engine-free scan ladder

Justin's idea, to build after F is scored. Replay the same positions as the
current cards, in passes:

1. find all checks (both sides);
2. checks and captures;
3. checks, captures and threats.

- **Answer key is computed, not engine-judged.** Checks and captures are
  exact enumerations in python-chess. Threats need a mechanical rule; first
  draft: a quiet move after which the mover has a new check, or a new capture
  that wins material by `hanging.see`. Settle the rule before building, and
  document what it excludes (as group F's scope was documented).
- **Score completeness**, e.g. "found 4 of 5 captures"; record misses per
  item type and side.
- **Include the opponent's side and weight it** — that is where the losses
  are (H2), not his own missed tactics (H1, null).
- **Loose timing first, then tighten**: the target is compressing the scan,
  not only doing it correctly.
- Use positions from his own cards (group F/P), since those are what his
  games produce. Needs new tick keys that don't collide with F/P (see "Tick
  keys").

### Plan review and build specs (2026-11-11)

Plain-language review of the plan above, at Justin's request (goal: general
improvement, no test): `chess/notes/2026-11-11-post-block-plan.md`. Build
specs, **not built**, in `chess/specs/` (index and shared definitions in
`specs/README.md`): **W** worked walkthroughs of the move routine, **S** scan
ladder, **G** guided play-through, **K** conversion play-outs. Nothing is
built or used before the block end.

- **`specs/S-scan-ladder.md` supersedes the "Group S (proposed)" draft
  above.** Checks/captures enumeration survives as warm-up rungs; added a
  target-first rung (own loose pieces), a lands/leaves rung (what the move
  changes), a two-moves-in-a-row threat rung asking for the biggest threat
  only, and a final rung (S6) that replaces group F with an SEE-only key.
- **Changes to the plan above:** at-board practice of the routine becomes a
  core item via correspondence games (fits the 10-minute windows); endgame
  study gets an active half (K); blitz carries one instruction only, the two
  looks (what can they take now; lands, leaves).
- **The pre-registration's "If it is null … would be pre-registered the
  same way" clause is not an obligation.** Justin decided (2026-10-23,
  restated 2026-11-11) against further formal tests. The slow-game idea
  stands; its pre-registration does not. The pre-registration text itself is
  left unedited.
- **Sizing numbers behind the specs** (F card positions, python-chess and
  `hanging.see` only, scratch script, descriptive, not a finding): per side
  median 1 check and 3 legal captures; own loose pieces median 1; opponent
  two-move threats under the draft rule median 3, p90 8, 86% same-piece.
  First-hang cause once per hung piece, n = 217: already capturable before
  the move 48%, moved piece lands en prise 22%, lost exchange on the capture
  square 14%, moved piece was the defender 8%, line opened 4%, other 4%.
  Card positions are the tail and carry ~10% label error.

### Parked for later (2026-11-25) — all three done by 2026-11-26

Captured at Justin's request while the endgame truth-check / time-map /
practice-deck work went first. No tests intended; these are study builds.

1. **Caro by variety.** — **DONE 2026-11-26**, see "Caro-Kann by variety"
   above. Original note: Recognise which Caro variety a game is in (Advance,
   Exchange, Panov, Classical 4…Bf5, Two Knights, Fantasy, others), find
   where each goes wrong for him (eval drop by move, clock, structure), and
   teach the concepts and plans most relevant to each, Chessbrah-style
   (plans first; flag which moves don't matter), with practice pages on
   chess-study. Context: book recovery in "The opening book, recovered from
   move times"; he has no sense of how the Advance and Exchange differ.
2. **Close read of ~30 recent losses** — **DONE 2026-11-26**, see "Review
   your own games" above. Original note: aimed at teaching a repeatable
   game-review method rather than at the 30 games themselves (fits the
   post-block plan's "rigorous habit of studying his games" and the
   Heisman-routine idea). Pick from the F block so it reflects current play.
3. **Trades from materially level positions.** — **DONE 2026-11-25**, see
   "Trades from materially level positions" above. Original note: Where does he trade when level
   and shouldn't? He had believed taking every even trade is right in any
   Caro, and also simplifies when short on clock; wants to know when each is
   sound. Measure: trade/simplification rate from level positions vs
   opponents (mirrored), by family (Caro vs London vs Englund), by clock, and
   what level endgames reached by trading score vs level middlegames kept
   (conditioning on reaching a phase biases this — design around it). Prior
   lead: piece trades that produce a pawn ending carry 1 big error in 107
   (plateau review addendum), so the act of trading is not itself where
   errors happen.

## chess-study: lessons, drills and play-outs (built 2026-11-16, parked)

Built at Justin's request while the group F block was still open, to be used
only after it is closed and scored. **Nothing here is a test, and nothing in
`chess-drills/` was touched**: the frozen page, `drills.done.v1` and
`drills.forward.v1` are byte-identical to before. The study page is a second
page (specs decision 6), `https://justinmorg.github.io/chess-study/`, not
linked from the drill page, storing under its own `localStorage` key
`study.v1`.

```
chess-study/index.html            static page, hand-maintained (one card runner, SVG board)
chess-study/data/index.json       manifest: groups, decks, card keys
chess-study/data/<deck>.json      generated decks (schema: scripts/studycards.py docstring)
chess/study/tb_cache.json         Lichess 7-man tablebase answers used by the build
chess/study/engine_cache.json     Stockfish 17.1 depth-20 answers used by the build
chess/scripts/build_study.py      manifest; `--all` rebuilds every deck
chess/scripts/build_study_routine.py    routine, anatomy, walk, s1-s6, s5b
chess/scripts/build_study_endgames.py   eg_lessons, eg_square, eg_kpk, eg_rook, eg_own, k1, k2
chess/scripts/build_study_openings.py   op_lessons, op_drills
chess/scripts/scanlib.py          checks / captures / loose / delta / threats (specs "Definitions"); `python3 scanlib.py` runs its tests
chess/scripts/studylib.py         corpus loader (all Lichess depth-12 blocks + pending, 3+2/5+0, 5,580 games)
chess/scripts/study_table.py      per-own-move scan table (cache in /tmp, selection only)
chess/scripts/studycards.py       deck schema, text helpers, validation
chess/scripts/studyauthor.py      DSL for authored cards; refuses to build a card whose claims fail
chess/scripts/tbprobe.py          tablebase client + cache
chess/scripts/enginecheck.py      engine checks + cache (STOCKFISH_PATH)
```

`python3 chess/scripts/build_study.py --all` is byte-identical on rerun and
needs neither network nor Stockfish while the corpus files and the two caches
are unchanged (verified with `STOCKFISH_PATH=/nonexistent`). Changing a deck
size or a seed will need both again. Needs `pip install chess`.

**Phone test suite:** `https://justinmorg.github.io/chess-study/?test=1`
(`build_study_test.py` -> `data/test.json`, `data/test_index.json`). Nine
cards on made-up positions exercising every step type and control, each
followed by `verify` steps ("did that work?"); the test hub runs automatic
checks (storage, piece rendering, fonts, all real decks load) and "Copy test
report" exports device details plus answers as JSON to paste into a chat.
Test mode stores under `study.test.v1`; `study.v1` is never touched. Card 5
is the live check of the `?fen=...#ai` play-out link form.

**Palette (2026-11-16, after the phone test):** Justin has deuteranomaly. The
page uses no green. Colour codes in deck JSON keep their letters but mean:
`g` blue (good / his own / found), `r` red, `y` light gold, `b` and `k`
black (the move under discussion). Arrows carry a white edge; tap reveals
add a tick / cross / plus badge so nothing depends on hue. Board is
grey-blue. Card text must not name a colour the page does not draw. The
first phone report (iPhone, Safari) passed everything except the flipped-board
check on test card 1, whose verify screen had dropped the flip and tint;
fixed. `?fen=...#ai` confirmed working on the phone: it opens "Play against
computer / From Position" with the FEN filled in, but on Random side and the
last-used strength, so K cards now say which side and strength to pick.

**Added 2026-11-25: deck `losses` (M), group "Where your games are lost", 14
lesson cards.** The material/visibility findings
(`notes/2026-11-25-material-segments-and-visibility.md`) bullet by bullet,
three lost games per mistake type. Built by `build_study_losses.py` from
`chess/study/losses_examples.json` (picked and checked by
`scripts/visibility/select_examples.py`: Stockfish 16, depth 18 for every
quoted eval, depth-14 self-play for the 15-move material lines; the builder
asserts each material claim and refuses to write a card that fails). Rebuild
needs no engine. Three first picks were swapped after reading the cards: two
"missed win" lines whose gain rested on a recapture blocked by check or a
temporary dip, and one "4-15 moves" line whose loss landed at the horizon;
the selector and builder now require the material change to persist.

**702 cards in 19 decks** (as of 2026-11-16; the manifest now holds 923 in 30 after the later groups).

| deck | n | kind | key |
|---|---|---|---|
| routine | 1 | lesson | authored; examples pulled from anatomy / s5 |
| anatomy (A) | 35 | lesson | his first hang per game, by cause class, scanlib only |
| walk (W) | 3 | lesson | spec W, six own moves each, text fully computed |
| s1 checks | 40 | drill | legal checking moves, both sides |
| s2 takes | 60 | drill | legal captures; SEE >= 100 "wins material" |
| s3 loose | 60 | drill | `scanlib.loose` |
| s4 lands, leaves | 100 | drill | `scanlib.delta` |
| s5 two in a row | 100 | drill | `scanlib.threats`, 42% empty |
| s5b different piece | 40 | drill | top threat different-piece |
| s6 two looks | 60 | drill | windows of 4-6 own moves, SEE-only, 28% decoys; the F replacement |
| eg_lessons | 9 | lesson | authored; every <= 7-man position tablebase-checked per move |
| eg_square | 16 | drill | tablebase; only positions where the plain rule and the tablebase agree |
| eg_kpk | 28 | drill | tablebase; exactly one move keeps the result |
| eg_rook | 15 | drill | Lucena, Philidor, rook behind pawn (unique tablebase move), piece/pawn trade |
| eg_own | 24 | drill | **engine-keyed**: Stockfish 17.1 depth 20, see below |
| k1 / k2 | 37 / 39 | play-out | spec K; links `lichess.org/?fen=...#ai` plus analysis board |
| op_lessons | 5 | lesson | authored; lines legality-checked, `ev=` ranges and answers engine-checked |
| op_drills | 30 | drill | authored; accepted moves within 70cp of engine best at depth 20 |

**Departures from `specs/` (which remain the reference for G, not built):**

- `delta` judges a capture on the whole exchange: BxN, PxB is not a hang
  although PxB alone has SEE 300 (`exchange` = SEE of the own move <= -150).
  Two cause classes were added: `blocks` (moved piece interrupts an own
  slider's defence) and `check` (already capturable, but the mover was in
  check: a check that also hit something; null-move view is impossible there,
  so a turn-flipped copy is used).
- Cause of every hang the opponent then took, all 134,774 own moves from own
  move 10 on, no eval filter (descriptive, not comparable to the 217-card
  table in `specs/README.md`): stale 2,352, lands 922, check 897, exchange
  783, leaves 381, opens 271, blocks 19, other 8.
- S2 is three stages (their captures; which win; own winning captures), not a
  per-piece three-way classification. S4 asks "lands" as a three-way choice
  and "leaves" as taps; "opens" is folded into the leaves key.
- Not implemented from spec S: par times and the last-20 stats line, self-tags
  (decision 5), a generalized `fbackup.py`. The page has "Copy my results as
  JSON" (object `study.v1`: per card n, ok, ok1, good/asked, ms, hist, flags).
  Decisions over 60s are flagged `slow`, not dropped.
- **The 60-position hand check of the threat rule (spec S section 6) has not
  been done.** Every tap/move reveal has "I think the key is wrong"; flags are
  in the export. Do the hand check, or read the first flags, before trusting
  s5/s5b.
- W text is entirely computed (no hand-written idea lines, so no tag syntax).
  Candidates found: W1 216, W2 2, W3 2 under the selection rules in
  `find_walks`; W3 additionally requires no own capture on the two stale
  moves and a >= 250cp fall, after the first pick turned out to be an even
  trade.
- Positions come from games not on the drill pages (`studylib.drilled_gids`),
  older and pending blocks first. Depth-12 evals are used only to select.

**eg_own is the one deck with an engine verdict as its key**, because "which
move holds a 12-piece ending" has no rule-based answer. Selection: plateau
blocks + Q2 2025 + pending, endgame per the 2026-11-16 note's definition, own
passed pawn, <= 16 men, eval -1.5 to +4, depth-12 win-chance drop >= 15
points, one per game; then Stockfish 17.1 depth 20 must put the played move
>= 150cp below best, at most two moves within 50cp of best, and >= 100cp
between those and the rest. Best-move type in the 24 kept: rook 9, king 5,
passed-pawn push 5, other pawn 5. So "support before pushing" is the theme
of the lesson, not a description of this deck: in 5 of 24 the push was the
right move and he delayed it.

**Opening figures on cards are computed at build time** (`stat()` in
`build_study_openings.py`) over the 5,580-game load, all years, so they
differ from the plateau-only figures elsewhere in this file. New here,
exploratory, small n:

- The London ...Nc6 tabiya is one position reached by two move orders (245
  games). Pooled, 4.Nf3 scores 49% (134) and 4.c4 51% (88). The 38% vs 57%
  split by move order is the same position and is noise. The hole is clock,
  not result.
- 1.d4 d5 2.Bf4 Nc6 3.e3 Bf5 4.c4 e6 5.Nc3 Bb4 6.Qb3: 17 of 31 games, 35%;
  engine -0.19 against +0.5 for Nf3 / cxd5 / Rc1. Qb3 is also -0.64 in the
  Nf3 / ...Bf5 / c4 / ...e6 version (...Nb4).
- Caro 3.Nc3 dxe4 4.Nxe4 Nf6 5.Ng5: 29 games, 31%, seven different replies.
- Panov 4.c4 Nc6 is fine (engine -0.30); the error is 5.Nc3 Bf5 (-2.9).
- Englund objective evals at depth 20 (White's view): 5.Bd2 Qxb2 +2.1,
  main line 8.Nd5 +2.1, 8.Rb3 +2.0. Score over 682 games: 50%.

### Review of all 30 decks (2026-12-22)

Every deck checked; 923 cards, no card added, dropped, or rekeyed, so saved
progress carries over. No test.

- **Page bugs.** (1) Answering only the gut call on a review card set `n = 1`:
  the card showed as done and `ok1` was never recorded. A drill card now counts
  as done only once it has `hist`. (2) New `#/d/<deck>/missed`: redo cards whose
  last attempt was not clean, linked under each deck.
- **Hub order.** `PATH` in `build_study.py` -> `path` in `index.json`: five
  stages with an "enough for now" count per deck, plus a Next up button.
  Reaching a deck's count (or its last card) shows the next item instead of the
  next card. `VIDEOS` in the same file adds YouTube links per stage, page
  `#/videos`; watch counts live in `study.v1` under `V-<youtube id>`. Metadata
  read off YouTube 2026-12-22, videos not watched. Danya's "Principles of Chess
  Endgames" covers pawn, knight and king topics; no rook-ending lesson found.
- **`caro_which`:** the plan options were in the same order as the varieties,
  so the second answer was always on the same button as the first. Reordered
  per card, never on the same button.
- **Pins.** `hanging.see` lets a pinned piece recapture. `scanlib.see_legal`
  plays the exchange out with legal moves. S2, S4, S5, S5b and S6 compared under
  both: 3 wrong keys (S5-NUNfb9aU-47, S6-d2WUaJZc-22, S6-KeDXxbzo-41), fixed.
  Selection still uses `see`. This covers the threat rule against pins only; the
  60-position hand check of spec S section 6 is still not done.
- **Engine re-check** of all 189 engine-judged or opening move steps: Stockfish
  16, 9s MultiPV 8, then 25-45s on 46 flagged. No accepted move clearly wrong
  (largest gaps 6.5-8.5 points: CB-kAemOaPl-59 g6, RV-UCumsXqa-54 Qb3,
  OM-QCBBGxwR-60 Rb8+; left in). 66 moves on 26 cards were refused though
  about equal to the best: `chess/study/also_ok.json`, applied in `write_deck`.
- **`review_lessons` claim corrected.** It said Look 1 would have caught most of
  the 20 material / mate losses. In 15 of 20 the punishing reply is an immediate
  check or capture, but the two looks flag only 5 of the 14 material ones.
- **`eg_lessons` overview** now points at the later finding that small endgames
  are level with opponents. Wording fixes in `losses`, `caro_lessons`, `walk`.
- **Rebuild trap.** Adding the F block to `data/` on 2026-11-24 silently changed
  what the 2026-11-16 decks select: `--all` replaced most S-ladder cards.
  Those builders now use `studylib.frozen()`. Add any new block to
  `LATER_BLOCKS`. Needs python-chess 1.x (`pip install "chess<2"`; 2.0 renamed
  `node.comment`). `eg_om` and `tr_keep` were re-written from the committed JSON.

### Endgame lessons: moving pieces, memory hooks, spaced recall (2026-12-22)

At Justin's request (animations; pop-culture mnemonics). No test.

- **Animation.** `build(..., anim=True)` writes `seq` (start FEN plus every ply of
  `play`) on a step; the page plays it, then settles on the step with its arrows.
  Tap the board to skip, a move chip to jump, Replay to repeat; off under
  prefers-reduced-motion. On for the DSL-built endgame decks. Answered moves
  slide on every deck.
- **Hooks.** `H` in `build_study_endgames.py`: 13 images, one per decision, never
  decorative. `stick="e4:X"` puts an emoji on a square. Basis: irrelevant
  interesting detail tends to hurt learning (Sundar & Adesope 2020); mnemonics are
  rated low utility, practice testing and spacing high (Dunlosky et al. 2013). So
  every hook points at a move and is then tested. Rules: titles and scenes only,
  no quotes or lyrics, no invented words for real people, no plot spoilers.
- **`eg_recall` (EH), 14 cards:** the same ideas on other positions, tablebase-checked;
  the hook is the hint and returns in the answer. `SPACED` in `build_study.py`; page
  `DAYS` = 1, 3, 7, 16, 35. Clean without the hint moves up a step, anything else
  goes back to 1 day. Fields `box`, `due` in `study.v1`; `#/d/<deck>/due`.
- Each lesson now ends with a question on a new position. Lesson keys unchanged.

## What this is for

The corpus exists to study **converting winning positions into wins**, which is
the main identified weakness. Group F (play-forward, Sep 2026) now runs
ahead of the P scans; see "Group F" and the pre-registration above. Current
focus (updated Aug 2026, after threads 1
and 2) is early-middlegame judgment in level, piece-heavy positions — the
largest loss flow — alongside the standing-threat re-scan and small-edge
endgame conversion. The earlier focus statement, kept for the record: endgame
technique, particularly
king and pawn endings. That's why the `[%eval]`/`[%clk]` pairing matters: the
questions being asked are about *where* an advantage evaporated and *how much
clock was left when it did*, which needs both series aligned ply by ply.
