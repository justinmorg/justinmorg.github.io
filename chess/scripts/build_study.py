#!/usr/bin/env python3
"""build_study — manifest for /chess-study, and the one entry point.

    python3 build_study.py            rebuild chess-study/data/index.json from the deck files
    python3 build_study.py --all      rebuild every deck first (routine, endgames, openings)

The page (chess-study/index.html) is static and hand-maintained; only the
JSON under chess-study/data/ is generated. Nothing here touches
chess-drills/ in any way: the frozen group F page and its localStorage keys
(drills.done.v1, drills.forward.v1) are left alone, and this page stores under
its own key, study.v1.

Offline rebuild: the tablebase and engine caches in chess/study/ are
committed, so --all reproduces the decks byte-identically without network or
Stockfish as long as the corpus files are unchanged.
"""
import os, sys, json, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "chess-study", "data")
BUILT = "2026-12-22"

GROUPS = [
    {"title": "Review your own games",
     "blurb": "The after-game habit: gut call, step through with no engine, find the turning point, name it, then check. Learned on your 30 most recent losses. From 2026-11-26.",
     "decks": [
         ("review_lessons", "RVL", "lesson", "How to review a game", "Five short cards: the routine, the four kinds of mistake, and what your last 30 losses say."),
         ("review_games", "RV", "drill", "Review your losses", "Your 30 most recent losses, newest first. Step through each one, find where it turned, name it, find the better move."),
     ]},
    {"title": "Where your games are lost",
     "blurb": "Your mistakes sorted by what you can see at the board (material, clocks, queens), then by how visible each one was. Three of your lost games for every point, with links. Exploratory, from 2026-11-25.",
     "decks": [
         ("losses", "M", "lesson", "Mistakes you can see, and ones you can't", "Fourteen short cards: where the damage happens, how often you'd even know, and what happens after a mistake."),
     ]},
    {"title": "Caro-Kann by variety",
     "blurb": "Tell the Advance, the Exchange and your 4...Nf6 line apart, know the plan against each White set-up, and judge the pawn moves where your Caro games go wrong. Exploratory, from 2026-11-26.",
     "decks": [
         ("caro_lessons", "CK", "lesson", "Caro-Kann by variety", "Five lessons: which Caro you are in, what your games say, and the plans for the Advance, the Exchange against c3, and 4...Nf6."),
         ("caro_which", "CW", "drill", "Which Caro is this?", "Positions from your games. Name the variety, then pick the plan."),
         ("caro_moves", "CB", "drill", "Good idea or mistake?", "Your Caro positions where you pushed a kingside pawn, ...d4 or ...e5. Was it right? Then find a good move. Engine-judged."),
     ]},
    {"title": "When to trade",
     "blurb": "Even trades from level material: safe when the game is even, costly when you are already better. Exploratory, from 2026-11-25.",
     "decks": [
         ("tr_lessons", "TRL", "lesson", "When to trade", "Five short cards: when your trades are safe, when they give your edge back, and trading short of time."),
         ("tr_keep", "TR", "drill", "Who's better? Trade or keep?", "Your positions with material level and a trade on offer. Judge who is better, decide whether to trade, then play. Engine-judged."),
     ]},
    {"title": "The move routine",
     "blurb": "The pre-move check: two looks for blitz, four steps when there is time. Read the first three, then work down the ladder. Every key is computed from the rules alone, with no engine.",
     "decks": [
         ("routine", "R", "lesson", "The routine", "The two looks, the four steps, and what a threat is. Five minutes."),
         ("anatomy", "A", "lesson", "Anatomy of a hang", "Pieces you lost in your own games, taken apart by cause."),
         ("walk", "W", "lesson", "Worked walkthroughs", "The whole routine run move by move on three stretches of your games."),
         ("s1", "S1", "drill", "Checks", "Warm-up. Every piece that can give check, both sides."),
         ("s2", "S2", "drill", "Takes", "Warm-up. What can be captured, and which captures win material."),
         ("s3", "S3", "drill", "Loose pieces", "Warm-up. Undefended, or attacked by something cheaper."),
         ("s4", "S4", "drill", "Lands, leaves", "Look 2. The move is named, not shown: is it safe where it lands, and what did it stop guarding?"),
         ("s5", "S5", "drill", "Two moves in a row", "They move twice. Find the biggest threat, or say there is none."),
         ("s5b", "S5b", "drill", "A different piece", "The threats you said you cannot picture: one piece moves, another captures."),
         ("s6", "S6", "drill", "The two looks", "Both looks on four to six consecutive moves of a real game. Replaces the play-forward cards."),
     ]},
    {"title": "Endgames",
     "blurb": "Your widest gap against same-rated opponents is in close endgames, most of all with a passed pawn on the board. Lessons first, then drills, then play-outs of your own positions against the computer.",
     "decks": [
         ("eg_lessons", "E", "lesson", "Endgame lessons", "Nine short lessons with moving pieces and one silly picture per key move. Checked move by move against a tablebase."),
         ("eg_recall", "EH", "drill", "Do you remember?", "The lesson ideas on new positions, with the picture as the hint. Cards come back after 1, 3, 7, 16 and 35 days."),
         ("eg_tm", "TM", "lesson", "What the endgame check found", "Six short cards from the 2026-11-25 tablebase and time check: where the gap is, where it isn't, and where your clock goes."),
         ("eg_om", "OM", "drill", "One move or many?", "Your endgame positions. Decide whether one move matters or lots will do, then play. Engine-judged."),
         ("eg_tb", "TB", "drill", "Win it or hold it", "Your own small endgames where only one to three moves kept the result. Checked against the tablebase."),
         ("eg_own", "PP", "drill", "Your passed pawns", "Close endgames from your games where a passed pawn was mishandled. Find the better move. Engine-judged."),
         ("eg_kpk", "KP", "drill", "King and pawn: the only move", "One move wins or one move draws. Opposition and key squares."),
         ("eg_square", "SQ", "drill", "The square of the pawn", "Does it queen, or does the king catch it? Answer without counting."),
         ("eg_rook", "RK", "drill", "Rook-ending methods", "Build the bridge, hold the third rank, put the rook behind the pawn."),
         ("k1", "K1", "playout", "Play-outs: small edge", "Your endgames at one to three pawns up that you did not win. Play them out on Lichess."),
         ("k2", "K2", "playout", "Play-outs: should be over", "Three to six pawns up and not won. Play them out until they are."),
     ]},
    {"title": "Openings",
     "blurb": "Openings are your strength, so this is a patch and not a course: the handful of lines where your games repeat the same error, the one London position you keep re-solving, and a default against first moves you have no reply to.",
     "decks": [
         ("op_lessons", "O", "lesson", "Opening lessons", "Move-by-move, with the idea behind each move and which moves do not matter."),
         ("op_drills", "OD", "drill", "Your move", "The positions from the lessons, and the exact spots where your games went wrong more than once."),
     ]},
]

# Decks whose cards come back on a schedule (page: DAYS). Clean without the hint moves a card up
# one step; anything else sends it back to tomorrow.
SPACED = ("eg_recall",)

# Suggested order shown at the top of the hub (2026-12-22). [deck id, cards that count as
# "enough for now"]; the page marks a stage done when every deck reaches its number, so
# nothing here asks for all 923 cards. Order: his own rule that review comes first, then the
# band that has not improved (+1 to +3, notes/2026-12-18 section 12), then endgames ahead
# ("Where study time should pay off"), then scanning, then the opening patch.
PATH = [
    {"title": "Set up the review habit",
     "why": "Two short lessons, then six of your losses. After that, one a day, or one of your own new losses instead.",
     "decks": [["review_lessons", 5], ["routine", 1], ["review_games", 6]]},
    {"title": "When you're slightly better",
     "why": "The one place your recent play has not improved: quiet decisions when you are one to three pawns' worth ahead.",
     "decks": [["losses", 14], ["tr_lessons", 5], ["tr_keep", 36]]},
    {"title": "Endgames you should win",
     "why": "Your widest gap against same-rated opponents. Finish with a handful of play-outs.",
     "decks": [["eg_tm", 6], ["eg_lessons", 9], ["eg_recall", 14], ["eg_own", 24], ["eg_om", 30], ["eg_rook", 15], ["k1", 8]]},
    {"title": "What can they do to me?",
     "why": "Scanning practice in small doses. Good for ten-minute gaps, and fine to mix in with the stages above.",
     "decks": [["anatomy", 10], ["s4", 25], ["s5b", 15], ["s5", 20], ["s6", 10]]},
    {"title": "The opening patch, once",
     "why": "Openings are already your strength. One pass, then leave them.",
     "decks": [["op_lessons", 5], ["op_drills", 30], ["caro_lessons", 5], ["caro_which", 24], ["caro_moves", 36]]},
]
# Videos per stage (2026-12-22). [id, title, channel, minutes, why]. A playlist has kind "list" and
# minutes None. Titles, channels and lengths read off YouTube on 2026-12-22; nobody has
# watched them for this page, so `why` says only what the title or description supports.
# First in each stage = shown as "Next to watch".
def V(vid, title, by, mins, why, kind="video"):
    url = "https://www.youtube.com/" + ("playlist?list=" if kind == "list" else "watch?v=") + vid
    return {"id": "V-" + vid, "url": url, "title": title, "by": by, "mins": mins, "why": why, "kind": kind}


VIDEOS = [
    [V("QzNzqBJVKEY", "Tips for Analyzing your Chess Games", "Eric Rosen", 9,
       "Short, and uses Lichess studies, the same place you'd save positions that don't make sense.")],
    [V("NKBbyDDzzmw", "Mastering Positional Chess", "Daniel Naroditsky", 43,
       "For the quiet moves, where nothing can be taken and you have to pick a plan."),
     V("hzb5cFrZfz4", "When to Exchange Pieces", "Robert Plunkett's Chess Lab", 17,
       "The same question as the trade decks: when a trade helps and when it hands the edge back. A small channel, so judge it for yourself.")],
    [V("mhUoe2JBxco", "Principles of Chess Endgames: King Activity", "Daniel Naroditsky", 29,
       "Start here. King moves are one of the two places your extra endgame errors come from."),
     V("W0Lw4ox_n_M", "Understanding Passed Pawns", "Daniel Naroditsky", 54,
       "Your gap is widest with a passed pawn on the board. Goes with the Your passed pawns deck."),
     V("D8yxw4t4F3A", "The Most Common Chess Mistakes: Missing Endgame Tactics", "Daniel Naroditsky", 12,
       "Short. Tactics don't stop when the pieces come off."),
     V("7EYY0JCuAlY", "Rook Endgames", "GM Josh Friedel, Saint Louis Chess Club", 49,
       "I didn't find a basic rook-ending lesson in Danya's series, so this fills in. Opens with building the bridge, as in the Rook-ending methods deck."),
     V("olIn0oJccHI", "Analyzing the Rook's Secrets (CCT endgames, part 2)", "Daniel Naroditsky", 52,
       "Rook endings from top-level games. Harder: save it for last."),
     V("PLT1F2nOxLHOfQI_hFiDnnWj4lb5KsviJ_", "Danya's whole endgame playlist (18 videos)", "Daniel Naroditsky", None,
       "Mostly pawn endings, where you already hold your own. For when you want more.", "list")],
    [V("PLUjxDD7HNNTgX_ufiNv85dHl5cNYOlyxK", "Slowbrah (19 videos)", "chessbrah", None,
       "Slow teaching games. Pause before a move and run the two looks yourself, then see what he says.", "list")],
    [V("HI0Q1obUbXA", "Play the Caro-Kann Against Everything, 1200-1400", "chessbrah (Eric Hansen)", 66,
       "Watch for the plans against each White set-up, not to copy moves: some of his lines may differ from yours."),
     V("0B8A_9sGGbM", "Play the Caro-Kann Against Everything, 1400-1600", "chessbrah (Eric Hansen)", 61,
       "The next one up, against players around your level."),
     V("PLUjxDD7HNNTjVEZ_1I8E28uav9t_ltDKX", "The whole Caro-Kann speedrun (12 videos)", "chessbrah (Eric Hansen)", None,
       "If you like the first two.", "list")],
]
assert len(VIDEOS) == len(PATH)
for _st, _v in zip(PATH, VIDEOS):
    _st["videos"] = _v
LATER = "Leave for later, or skip: the walkthroughs, S1 to S3, and the small-endgame decks (TB, KP, SQ), where you already hold your own; and K2, once K1 feels easy."


def main():
    if "--all" in sys.argv:
        # build_study_egtruth.py and build_study_trades.py need their analysis tables (see their docstrings) and are run on their own
        for script in ("build_study_routine.py", "build_study_endgames.py", "build_study_openings.py", "build_study_losses.py",
                       "build_study_caro.py", "build_study_review.py"):
            subprocess.check_call([sys.executable, os.path.join(HERE, script)])
    groups = []
    for g in GROUPS:
        decks = []
        for did, tag, kind, title, blurb in g["decks"]:
            p = os.path.join(OUT, did + ".json")
            if not os.path.exists(p):
                print("missing deck, skipped:", did)
                continue
            d = json.load(open(p, encoding="utf-8"))
            decks.append({"id": did, "tag": tag, "kind": kind, "title": title, "blurb": blurb,
                          "keys": [c["k"] for c in d["cards"]]})
            if did in SPACED:
                decks[-1]["spaced"] = True
        groups.append({"title": g["title"], "blurb": g["blurb"], "decks": decks})
    size = {d["id"]: len(d["keys"]) for g in groups for d in g["decks"]}
    for st in PATH:
        for did, n in st["decks"]:
            assert 0 < n <= size[did], (did, n)
    man = {"built": BUILT, "path": PATH, "later": LATER,
           "lede": "Lessons, drills and play-outs built from your own games.",
           "groups": groups}
    json.dump(man, open(os.path.join(OUT, "index.json"), "w", encoding="utf-8"), ensure_ascii=False,
              separators=(",", ":"), sort_keys=True)
    n = sum(len(d["keys"]) for g in groups for d in g["decks"])
    print("manifest: %d decks, %d cards" % (sum(len(g["decks"]) for g in groups), n))


if __name__ == "__main__":
    main()
