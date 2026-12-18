#!/usr/bin/env python3
"""Do players err less when the OTHER side has more time? Panel (Justin not in it). Exploratory.
 A  all moves 4+: loss by other side's clock, controls added in steps (game-clustered 95%).
 B  does the mover speed up when the other side is short?
 C  the clean version: a panel player's usual pace, measured in his OTHER games that month, against the
    loss of the opponents he meets. Habit cannot be caused by how messy this game is. Player-clustered."""
import os, re
from multiprocessing import Pool
import numpy as np
from common import panel_files, games
from punish import seq
from clockpanel import CK
MV = re.compile(r'(?:^|[\s}])(?:\d+\.+\s*)?([KQRBN]?[a-h]?[1-8]?x?[a-h][1-8](?:=[QRBN])?|O-O(?:-O)?)[+#]?(?=\s)')
def one(f):
    R, S = [], []; pl = os.path.basename(f).split('_')[0]
    for h, t in games(f):
        try: E = int(h['WhiteElo']), int(h['BlackElo'])
        except (KeyError, ValueError): continue
        if abs(E[0]-E[1]) > 150: continue
        L = seq(t); c = [int(a)*3600+int(b)*60+int(x) for a, b, x in CK.findall(t)]
        if len(c) < len(L) or len(L) < 8: continue
        five = h['TimeControl'] == '300+0'; inc = 0 if five else 2; gid = hash(h['GameId']) & 0x7fffffffffff; s = 0 if h['White'] != 'OPP' else 1
        mv = [m for m in MV.findall(t.split('\n\n', 1)[-1])]; caps = np.cumsum([('x' in m) for m in mv]) if len(mv) == len(L) else None
        for i in range(6, len(L)):
            vol = min(60, 100*(L[i-1]+L[i-2]+L[i-3]+L[i-4])); R.append((gid, 100*L[i], five, i//2+1, c[i-2], c[i-1], c[i-2]-c[i]+inc, E[i % 2], vol, caps[i-1] if caps is not None else -1, c[i-3]-c[i-1]+inc))
        a = c[s::2]; o = L[1-s::2]
        if len(a) > 11: S.append((five, (300 if five else 180)-a[11]+12*inc, E[s], E[1-s], sum(o), len(o), sum(o[12:]), max(len(o)-12, 0), (a[24] if len(a) > 24 else np.nan), sum(L[s::2]), len(L[s::2])))
    return np.array(R, float), [(pl, f)+x for x in S]
B = lambda x, e: [(np.digitize(x, e) == k)*1. for k in range(len(e)+1)]
def ols(X, y, g, w=None):
    w = np.ones(len(y)) if w is None else w; A = np.linalg.pinv((X*w[:, None]).T@X); b = A@((X*w[:, None]).T@y); e = (y-X@b)*w
    _, g = np.unique(g, return_inverse=True); M = np.column_stack([np.bincount(g, X[:, q]*e) for q in range(X.shape[1])]); return b, 1.96*np.sqrt(np.diag(A@(M.T@M)@A))
if __name__ == '__main__':
    with Pool(2) as P: O = P.map(one, panel_files())
    D = np.vstack([o[0] for o in O if len(o[0])]); S = [x for o in O for x in o[1]]; E = [10, 20, 30, 60, 120]; CN = ['<10', '10-19', '20-29', '30-59', '60-119']
    print('parsed capture counts for %.1f%% of moves' % (100*(D[:, 9] >= 0).mean()))
    for five in (0, 1):
        T = D[(D[:, 2] == five) & (D[:, 9] >= 0)]; print('\n', ['3+2', '5+0'][five], len(T), 'moves', len(np.unique(T[:, 0])), 'games'); one_ = [np.ones(len(T))]
        mv = B(T[:, 3], [7, 10, 13, 16, 19, 22, 26, 31, 36, 41, 46, 56])[1:]; elo = [(T[:, 7]-1450)/100]; oth = B(T[:, 5], E)[:5]; own = B(T[:, 4], E)[:5]; vol = B(T[:, 8], [2, 5, 10, 20, 35])[1:]; cap = B(T[:, 9], [2, 4, 6, 8, 10, 13, 16, 20])[1:]; th = B(T[:, 10], [3, 6, 11, 21])[1:]
        for nm, bl in (('A move no, rating, own clock', [mv, elo, own]), ('A + recent mistakes both sides', [mv, elo, own, vol]), ('A + pieces traded', [mv, elo, own, vol, cap]), ("A + other side's last think", [mv, elo, own, vol, cap, th])):
            b, se = ols(np.column_stack(one_+oth+[c for q in bl for c in q]), T[:, 1], T[:, 0]); print('  %-34s' % nm, ' | '.join('%s %+.2f±%.2f' % (n, b[k+1], se[k+1]) for k, n in enumerate(CN)))
        b, se = ols(np.column_stack(one_+oth+mv+elo+own+cap), np.clip(T[:, 6], 0, 60), T[:, 0]); print('  B seconds spent by mover          ', ' | '.join('%s %+.2f±%.2f' % (n, b[k+1], se[k+1]) for k, n in enumerate(CN)))
    print('\nC  habit measured in other games')
    for five in (0, 1):
        X = [s for s in S if s[2] == five]; by = {}
        for s in X: by.setdefault(s[1], []).append(s)
        for lab, col in (('opening pace, seconds used by move 12', 3), ('clock left at move 25', 10)):
            rows = []
            for f, v in by.items():
                z = np.array([s[col] for s in v], float); ok = ~np.isnan(z)
                if ok.sum() < 40: continue
                tot, n = np.nansum(z), ok.sum()
                for s, zz, k in zip(v, z, ok): rows.append((s[0], (tot-(zz if k else 0))/(n-k), s[4], s[5], s[6], s[7], s[8], s[9], s[11], s[12]))
            pl = np.array([r[0] for r in rows]); A = np.array([r[1:] for r in rows], float); Z = np.column_stack([np.ones(len(A)), A[:, 0]/10, (A[:, 1]-1450)/100, (A[:, 2]-1450)/100]); out = []
            for nm, i, j in (('opponents, all moves', 3, 4), ('opponents, moves 13+', 5, 6), ('own loss', 7, 8)):
                k = A[:, j] > 0; b, se = ols(Z[k], 100*A[k, i]/A[k, j], pl[k], A[k, j]); out.append('%s %+.3f±%.3f' % (nm, b[1], se[1]))
            print('  %s %s: %d games, %d players, habit sd %.0fs; loss per +10s: ' % (['3+2', '5+0'][five], lab, len(A), len(set(pl)), np.std(A[:, 0])), ' | '.join(out))
