#!/usr/bin/env python3
"""3+2 only: clock at move 25 by period, and how much of the fall in own loss is clock mix. Exploratory."""
import re
import numpy as np
from common import own_files, games
from punish import seq
rng = np.random.default_rng(23); G = {}
for f in own_files():
    for h, t in games(f):
        if h['TimeControl'] != '180+2': continue
        me = 0 if h['White'] == 'jamorgan' else 1
        ck = [int(a)*3600+int(b)*60+int(c) for a, b, c in re.findall(r'%clk (\d+):(\d+):(\d+)', t)]; L = seq(t)
        if len(ck) < len(L): continue
        G[h['GameId']] = (h['UTCDate'], {s: [(i//2+1, 180 if i < 2 else ck[i-2], ck[i], l) for i, l in enumerate(L) if i % 2 == (me if s == 'me' else 1-me)] for s in ('me', 'op')})
G = list(G.values())
def sel(a, b): return [g for d, g in G if a <= d < b]
def at25(X, s): return np.array([g[s][24][2] for g in X if len(g[s]) > 24 and len(g['me' if s == 'op' else 'op']) > 24], float)
for a, b in (('2025.04', '2025.07'), ('2025.07', '2026.01'), ('2026.01', '2026.09.03'), ('2026.09.03', '2026.11.07'), ('2026.11.07', '2026.11.25'), ('2026.11.25', '2027')):
    X = sel(a, b); m, o = at25(X, 'me'), at25(X, 'op'); print(a, b, len(X), 'clock at move 25: me %.0f +-%.0f  opp %.0f' % (m.mean(), 1.96*m.std()/len(m)**.5, o.mean()))
P, N = sel('2025.04', '2026.09.03'), sel('2026.11.07', '2027')
for s in ('me', 'op'):
    a, b = at25(N, s), at25(P, s); al = np.r_[a, b]; q = [(lambda z: z[:len(a)].mean()-z[len(a):].mean())(rng.permutation(al)) for _ in range(5000)]
    print(s, 'recent %.1f plateau %.1f p=%.4f' % (a.mean(), b.mean(), np.mean(np.abs(q) >= abs(a.mean()-b.mean()))))
bk = lambda c: 0 if c <= 15 else 1 if c <= 30 else 2 if c <= 60 else 3 if c <= 120 else 4
def tab(X, s):
    T = np.zeros((5, 2))
    for g in X:
        for fm, c0, c1, l in g[s]: T[bk(c0)] += (l, 1)
    return T
for s in ('me', 'op'):
    p, n = tab(P, s), tab(N, s); rp, rn = 100*p[:, 0]/p[:, 1], 100*n[:, 0]/n[:, 1]; sp, sn = p[:, 1]/p[:, 1].sum(), n[:, 1]/n[:, 1].sum()
    print(s, 'clock <=15/30/60/120/more  share', np.round(100*sp, 1), np.round(100*sn, 1), 'loss', np.round(rp, 2), np.round(rn, 2))
    print('   total %.3f = clock mix %.3f + better at same clock %.3f' % ((sn*rn).sum()-(sp*rp).sum(), ((sn-sp)*(rp+rn)/2).sum(), ((rn-rp)*(sp+sn)/2).sum()))
