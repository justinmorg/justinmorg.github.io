#!/usr/bin/env python3
"""Clock and error rate, panel plus Justin's plateau. Exploratory.
Move level: loss on moves 13+, eval within +/-300cp before the move, spend/clock known.
Rates are standardized to a common mix of move band x eval band x rating band x 'chance' (opponent
just lost >=15 pts); intervals are 95% game-clustered, weights treated as fixed."""
import glob, re, sys
from multiprocessing import Pool
import numpy as np
from common import own_files, panel_files, games, EV, MATE_CP, winprob
CK = re.compile(r'\[%clk (\d+):(\d+):(\d+)\]')
def one(f):
    R = []; own = 'jamorgan' in f
    for h, t in games(f):
        if own and not '2025.04.01' <= h['UTCDate'] <= '2026.09.02': continue
        try: E = int(h['WhiteElo']), int(h['BlackElo'])
        except (KeyError, ValueError): continue
        if abs(E[0]-E[1]) > 150: continue
        ev = EV.findall(t); ck = [int(a)*3600+int(b)*60+int(c) for a, b, c in CK.findall(t)]
        if len(ck) < len(ev): continue
        inc = 2 if h['TimeControl'] == '180+2' else 0; gid = hash(h['GameId']) & 0x7fffffffffff
        prev = 0.0; pl = 0.0
        res = {'1-0': 1., '0-1': 0., '1/2-1/2': .5}.get(h['Result'])
        for i, e in enumerate(ev):
            s = 1 if i % 2 == 0 else -1
            c = s*MATE_CP if e in ('#0', '#-0') else (-MATE_CP if '-' in e else MATE_CP) if e[0] == '#' else float(e)*100
            l = max(0., winprob(s*prev)-winprob(s*c)); m = i//2+1
            if m > 12 and abs(prev) <= 300 and i >= 2 and res is not None:
                R.append((gid, inc, m, s*prev, E[i % 2], ck[i-2], ck[i-1], ck[i-2]-ck[i]+inc, l, pl >= .15, res if s == 1 else 1-res, h['White' if s == 1 else 'Black'] == ('jamorgan' if own else 'x') , own))
            prev = c; pl = l
    return np.array(R, float).reshape(-1, 13)
def fit(D, cols, fe=None):
    """OLS of loss (pts) on nuisance dummies + named dummy blocks, game-clustered SE. cols: {name: (int codes, K, ref)}"""
    n = len(D); m = D[:, 2].astype(int); B = []
    mb = np.digitize(m, [16, 19, 22, 26, 31, 36, 41, 46, 56]); eb = np.digitize(D[:, 3], [-200, -100, -50, 0, 50, 100, 200])
    X = [np.ones(n), (D[:, 4]-1450)/100, D[:, 9]]
    X += [(mb == k)*1. for k in range(1, 10)]+[(eb == k)*1. for k in range(8) if k != 4]; pos = {}
    for nm, (c, K, ref) in cols.items():
        for k in range(K):
            if k != ref: pos[nm, k] = len(X); X.append((c == k)*1.)
    X = np.column_stack(X); y = 100*D[:, 8]
    if fe is not None:
        _, g = np.unique(fe, return_inverse=True); c = np.bincount(g)
        X = X-np.column_stack([np.bincount(g, X[:, q])/c for q in range(X.shape[1])])[g]; y = y-(np.bincount(g, y)/c)[g]; X[:, 0] = 1
    A = np.linalg.pinv(X.T@X); b = A@(X.T@y); e = y-X@b; _, gi = np.unique(D[:, 0], return_inverse=True)
    M = np.column_stack([np.bincount(gi, X[:, q]*e) for q in range(X.shape[1])]); V = A@(M.T@M)@A
    return {k: (b[p], 1.96*V[p, p]**.5) for k, p in pos.items()}
def show(tag, names, r, block, codes):
    print('  '+tag); print('    '+' | '.join('%s %s (n=%d)' % (nm, '%+.2f±%.2f' % r[block, k] if (block, k) in r else 'ref', (codes == k).sum()) for k, nm in enumerate(names)))
if __name__ == '__main__':
    with Pool(2) as P: X = {'panel': np.vstack(P.map(one, panel_files())), 'own plateau games, both sides': np.vstack(P.map(one, own_files()))}
    u = np.unique(X['panel'][:, [0, 2, 8, 5]], axis=0, return_index=True)[1]; X['panel'] = X['panel'][np.sort(u)]
    J = X['own plateau games, both sides']; X['Justin only'] = J[J[:, 11] == 1]
    CB = [10, 20, 30, 60, 120]; CN = ['<10s', '10-19', '20-29', '30-59', '60-119', '120+']
    DB = [-60, -30, -10, 10, 30, 60]; DN = ['60+ behind', '30-60 beh', '10-30 beh', 'level', '10-30 ahead', '30-60 ahead', '60+ ahead']
    print('Loss per move (points), moves 13+, eval within 3 pawns, adjusted for move number, eval, rating, just-missed-chance')
    for nm, D in X.items():
        print('\n=====', nm, len(D), 'moves,', len(np.unique(D[:, 0])), 'games, mean loss %.2f' % (100*D[:, 8].mean()))
        for inc, tc in ((2, '3+2'), (0, '5+0')):
            T = D[D[:, 1] == inc]; o, p = np.digitize(T[:, 5], CB), np.digitize(T[:, 6], CB); d = np.digitize(T[:, 5]-T[:, 6], DB)
            r = fit(T, {'own': (o, 6, 5), 'opp': (p, 6, 5)}); print(' ', tc); show('own clock (opp clock held)', CN, r, 'own', o); show('opponent clock (own held)', CN, r, 'opp', p)
            show('lead over opponent (own clock held)', DN, fit(T, {'own': (o, 6, 5), 'd': (d, 7, 3)}), 'd', d)
            print('    mean spend by own clock', [round(float(np.clip(T[o == k, 7], 0, 60).mean()), 1) for k in range(6)])
        o = np.digitize(D[:, 5], CB); five = (D[:, 1] == 0)*1
        r = fit(D, {'own': (o, 6, 5), 'five': (five, 2, 0), 'ix': (np.where(five == 1, o, 5), 6, 5)})
        print('  increment: extra loss in 5+0 over 3+2 beyond the gap at 120+ (%+.2f)' % r['five', 1][0]); show('', CN, r, 'ix', o)
        for inc, tc in ((2, '3+2'), (0, '5+0')):
            T = D[(D[:, 1] == inc) & (D[:, 2] == 25) & (np.abs(D[:, 3]) <= 100)]; g = np.digitize(T[:, 5]-T[:, 6], DB)
            print('  score, level eval at move 25,', tc, ' | '.join('%s %.0f%% (%d)' % (DN[k], 100*T[g == k, 10].mean(), (g == k).sum()) for k in range(7)))
