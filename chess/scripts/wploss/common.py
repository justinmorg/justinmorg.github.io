"""Winning chances lost per move: shared loader. Own files, pending/ and the panel.
Loss = drop in Lichess win probability on a move (clipped at 0), from the stored
depth-12 evals, averaged over all moves. 'Big' = a drop of >= 15 points, move 13+."""
import glob, gzip, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from hanging import winprob, MATE_CP  # noqa: E402
DATA = os.path.join(HERE, '..', '..', 'data')
TAG = re.compile(r'\[(\w+) "([^"]*)"\]')
EV = re.compile(r'\[%eval ([^\]]+)\]')
COLS = 'gid name elo opp_elo tc loss n big nbig date'.split()

def own_files():
    return [f for d in ('/jamorgan*_analyzed.pgn.gz', '/pending/*.pgn.gz', '/postf/*.pgn.gz') for f in sorted(glob.glob(DATA + d))]

def panel_files():
    return sorted(glob.glob(DATA + '/panel/ann/*.pgn.gz'))

def games(path):
    for t in re.split(r'(?=\[Event )', gzip.open(path, 'rt', errors='replace').read()):
        h = dict(TAG.findall(t))
        if h.get('TimeControl') in ('180+2', '300+0') and 'GameId' in h:
            yield h, t

def sides(path):
    """One row per player per game (COLS)."""
    out = []
    for h, t in games(path):
        try:
            elo = int(h['WhiteElo']), int(h['BlackElo'])
        except (KeyError, ValueError):
            continue
        prev, a = 0.0, [[0.0, 0, 0, 0], [0.0, 0, 0, 0]]
        for i, e in enumerate(EV.findall(t)):
            s = 1 if i % 2 == 0 else -1
            if e in ('#0', '#-0'):
                c = s * MATE_CP
            elif e[0] == '#':
                c = -MATE_CP if '-' in e else MATE_CP
            else:
                c = float(e) * 100
            d = max(0.0, winprob(s * prev) - winprob(s * c))
            r = a[i % 2]
            r[0] += d; r[1] += 1
            if i // 2 + 1 > 12:
                r[3] += 1; r[2] += d >= 0.15
            prev = c
        for j, nm in ((0, h['White']), (1, h['Black'])):
            if a[j][1]:
                out.append((h['GameId'], nm, elo[j], elo[1 - j], h['TimeControl'], *a[j], h['UTCDate']))
    return out

def load(paths):
    return list({r[:4]: r for p in paths for r in sides(p)}.values())
