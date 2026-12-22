# postf/

Games played after the group F block closed (2026-11-24 23:28:25 CT).
**Not part of the settled corpus**, and not in `pending/` on purpose:
`studylib.py` globs `pending/`, so a file there would change the chess-study
decks on their next rebuild.

`jamorgan_2026postF_annotated.pgn.gz`: 146 rated 3+2 games, 2026-11-25 to
2026-12-18 16:02 UTC, exported from Lichess and annotated with `annot_inc.py`
(depth 12, SF16). Used by `chess/scripts/wploss/`.

`jamorgan_2026postF_b_annotated.pgn.gz`: the next 29 rated 3+2 games,
2026-12-18 18:44 to 2026-12-22 17:20 UTC, same export and annotation. Scripts
in `wploss/` read both files, so open-ended date ranges in them now include
these games; cap the range at 2026-12-18 16:02:20 UTC to reproduce the
2026-12-18 note.
