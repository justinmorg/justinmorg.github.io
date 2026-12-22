#!/usr/bin/env python3
"""Did Caro games improve more than the rest after the Caro cards (live 2026-11-26)? 3+2. Difference in
differences on loss per move, game bootstrap + permutation of the date label within group. Exploratory."""
import re
import numpy as np
from common import own_files, games
from punish import seq
rng = np.random.default_rng(23); G = {}
for f in own_files():
    for h, t in games(f):
        if h['TimeControl'] != '180+2' or h['UTCDate'] < '2025.04.01': continue
        me = 0 if h['White'] == 'jamorgan' else 1; o = h.get('Opening', ''); L = seq(t); a, b = np.array(L[me::2]), np.array(L[1-me::2])
        k = 'White' if me == 0 else 'Caro' if 'Caro' in o else 'Black other'
        v = 'Exchange' if 'Exchange' in o else 'Advance' if 'Advance' in o else 'Classical/4.Nxe4 etc' if 'Caro' in o else ''
        s = .5 if '1/2' in h['Result'] else float((h['Result'] == '1-0') == (me == 0))
        x = [a.sum(), len(a), a[:12].sum(), len(a[:12]), a[12:25].sum(), len(a[12:25]), a[25:].sum(), len(a[25:]), b.sum(), len(b)]
        p = 0 if h['UTCDate'] <= '2026.09.02' else 1 if h['UTCDate'] < '2026.11.26' else 2
        G[h['GameId']] = (k, v, p, s, *x)
R = list(G.values()); K = np.array([r[0] for r in R]); V = np.array([r[1] for r in R]); P = np.array([r[2] for r in R]); X = np.array([r[3:] for r in R], float)
C = (('all moves', 1), ('moves 1-12', 3), ('moves 13-25', 5), ('moves 26+', 7), ('opponents', 9)); rt = lambda A, c: 100*A[:, c].sum()/A[:, c+1].sum()
def ci(A, c): q = [rt(A[rng.integers(0, len(A), len(A))], c) for _ in range(1000)]; return 1.96*np.std(q)
for k in ('Caro', 'Black other', 'White'):
    print('\n'+k, [int(((K == k) & (P == p)).sum()) for p in range(3)], 'score %', [round(100*X[(K == k) & (P == p), 0].mean(), 1) for p in range(3)])
    for n, c in C: print('  %-12s' % n, ' | '.join('%.2f±%.2f' % (rt(X[(K == k) & (P == p)], c), ci(X[(K == k) & (P == p)], c)) for p in range(3)))
print('\ndiff in diff: (Caro after - before) - (rest after - before); before = plateau (then all games before Nov 26)')
for bn, bp in (('plateau', [0]), ('everything before', [0, 1])):
    use = np.isin(P, bp+[2]); x, a, z = X[use], P[use] == 2, K[use] == 'Caro'
    for n, c in C[:4]:
        d = lambda a: (rt(x[z & a], c)-rt(x[z & ~a], c))-(rt(x[~z & a], c)-rt(x[~z & ~a], c)); o = d(a); q = []
        for _ in range(4000):
            b = a.copy(); b[z] = rng.permutation(a[z]); b[~z] = rng.permutation(a[~z]); q.append(d(b))
        print('  %-18s %-12s %+.2f ± %.2f  p=%.3f' % (bn, n, o, 1.96*np.std(q), np.mean(np.abs(q) >= abs(o))))
print('\nvarieties (own loss all | moves 1-12 | games), plateau -> since Nov 26')
for v in sorted(set(V)-{''}): A, B = X[(V == v) & (P == 0)], X[(V == v) & (P == 2)]; print('  %-22s %.2f -> %.2f | %.2f -> %.2f | %d, %d' % (v, rt(A, 1), rt(B, 1), rt(A, 3), rt(B, 3), len(A), len(B)))
