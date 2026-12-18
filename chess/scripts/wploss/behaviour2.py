#!/usr/bin/env python3
"""Follow-ups to behaviour.py: queen trades, quick moves, judgement errors, playing while ahead (3+2)."""
import io
from datetime import datetime
import numpy as np, chess, chess.pgn
from behaviour import load
from common import own_files, games
from oppclock import ols2
G = load(); rec = lambda g: g['d'] >= datetime(2026, 11, 7); pla = lambda g: g['d'] < datetime(2026, 9, 3)
K = {g['id']: g for g in G if rec(g) or pla(g)}
# who offers the queen trade: side making the FIRST queen capture of the pair, and his eval when it starts
T = {}
for f in own_files():
    for h, t in games(f):
        if h['GameId'] not in K or h['GameId'] in T: continue
        g = chess.pgn.read_game(io.StringIO(t)); b = g.board(); me = h['White'] == 'jamorgan'; last = None; r = K[h['GameId']]['r']; e = None
        for i, m in enumerate(g.mainline_moves()):
            if i >= len(r): break
            v = b.piece_type_at(m.to_square) if b.is_capture(m) else None
            if v == 5:
                if last and i-last[0] <= 2 and last[1] != b.turn: e = (i//2+1, last[1] == me, last[2]); break
                last = (i, b.turn, (r[i][8] if b.turn == me else -r[i][8]))
            b.push(m)
        T[h['GameId']] = e
for nm, s in (('plateau', pla), ('since Nov 7', rec)):
    k = [i for i in K if s(K[i])]; e = [T[i] for i in k if T[i] and T[i][0] <= 25]; n = len(k)
    print('%-12s n=%d even queen trades by move 25: %.1f%%; he takes first %.1f%%, opponent first %.1f%%; he was +1 or better %.1f%%, within 1 %.1f%%, -1 or worse %.1f%%' % (nm, n, 100*len(e)/n, 100*sum(x[1] for x in e)/n, 100*sum(not x[1] for x in e)/n, 100*sum(x[2] >= 100 for x in e)/n, 100*sum(abs(x[2]) < 100 for x in e)/n, 100*sum(x[2] <= -100 for x in e)/n))
# does having queens off explain either fall?
R = []
for j, g in enumerate(K.values()):
    for x in g['r']: R.append((j, 100*x[2], x[0], rec(g), x[1], x[1] > g['qoff'], x[9], x[8], x[4], x[3], x[11]))
D = np.array(R, float); B = lambda x, e: [(np.digitize(x, e) == k)*1. for k in range(1, len(e)+1)]
for s, n in ((1, 'own'), (0, 'opp')):
    T_ = D[D[:, 2] == s]; mv = B(T_[:, 4], [7, 13, 19, 26, 36, 46])
    print(n, 'fall: move number only', ols2(T_, mv), '| + queens off', ols2(T_, mv+[T_[:, 5]]), '| + men left', ols2(T_, mv+[T_[:, 5]]+B(T_[:, 6], [6, 10, 14, 18, 22, 26])))
for s, n in ((1, 'own'), (0, 'opp')):
    for q, l in ((0, 'queens on '), (1, 'queens off')):
        z = (D[:, 2] == s) & (D[:, 5] == q) & (D[:, 4] > 12); print('  %s %s m13+ loss %.2f -> %.2f' % (n, l, D[z & (D[:, 3] == 0), 1].mean(), D[z & (D[:, 3] == 1), 1].mean()))
print('judgement big errors per 100 own moves, plateau -> recent (opp)')
def line(l, f):
    o = []
    for s in (1, 0):
        z = (D[:, 2] == s) & f; o += ['%.2f -> %.2f' % tuple(100*((D[:, 9] == 6) & z & (D[:, 3] == r)).sum()/(z & (D[:, 3] == r)).sum() for r in (0, 1))]
    print('  %-22s %s   (opp %s)' % (l, *o))
for l, f in (('moves 1-12', D[:, 4] <= 12), ('moves 13-25', (D[:, 4] > 12) & (D[:, 4] <= 25)), ('moves 26+', D[:, 4] > 25), ('level (within 1)', np.abs(D[:, 7]) < 100), ('+1 to +3', (D[:, 7] >= 100) & (D[:, 7] < 300)), ('+3 or better', D[:, 7] >= 300), ('-1 or worse', D[:, 7] <= -100), ('taking 0-2s', D[:, 8] <= 2), ('taking 3-9s', (D[:, 8] > 2) & (D[:, 8] < 10)), ('taking 10s+', D[:, 8] >= 10)): line(l, f)
