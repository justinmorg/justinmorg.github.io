#!/usr/bin/env python3
"""Split loss per move into (a) moves right after the other side erred by >= T win points ('chances')
and (b) all other moves. Both sides, plateau vs since Nov 7. Exploratory."""
import sys
import numpy as np
from common import own_files, panel_files, games, EV, MATE_CP, winprob
def seq(t):
    prev = 0.0; out = []
    for i, e in enumerate(EV.findall(t)):
        s = 1 if i % 2 == 0 else -1
        c = s*MATE_CP if e in ('#0', '#-0') else (-MATE_CP if '-' in e else MATE_CP) if e[0] == '#' else float(e)*100
        out.append(max(0.0, winprob(s*prev) - winprob(s*c))); prev = c
    return out
def load():
    d = {}
    for f in own_files():
        for h, t in games(f): d[h['GameId']] = (h['UTCDate'], 0 if h['White'] == 'jamorgan' else 1, seq(t))
    return d.values()
def vec(me, L, T):
    # per side [0]=me,[1]=opp: n_chance, loss_chance, n_other, loss_other, punished(loss<.05)
    v = np.zeros(10)
    for i, l in enumerate(L):
        k = 0 if i % 2 == me else 5
        if i and L[i-1] >= T: v[k] += 1; v[k+1] += l; v[k+4] += l < .05
        else: v[k+2] += 1; v[k+3] += l
    return v
def st(M):
    s = M.sum(0); o = []
    for k in (0, 5):
        a = s[k:k+5]; n = a[0]+a[2]
        o += [100*(a[1]+a[3])/n, 100*a[0]/n, 100*a[1]/a[0], 100*a[3]/a[2], 100*a[4]/a[0], 100*a[1]/n, 100*a[3]/n]
    return np.array(o)
NM = ['loss/move', 'chances, % of moves', 'loss on a chance', 'loss on other moves', 'punished %', 'contribution: chances', 'contribution: other']
if __name__ == '__main__':
    G = list(load()); rng = np.random.default_rng(23)
    for T in (.10, .15, .20):
        B = np.array([vec(m, L, T) for d, m, L in G if '2025.04.01' <= d <= '2026.09.02'])
        N = np.array([vec(m, L, T) for d, m, L in G if d >= '2026.11.07'])
        A = np.r_[N, B]; n = len(N); o, b = st(N), st(B); q = []
        for _ in range(3000):
            i = rng.permutation(len(A)); q.append(st(A[i[:n]]) - st(A[i[n:]]))
        p = (np.abs(q) >= np.abs(o-b)).mean(0)
        print('\nT=%.2f  games %d vs %d' % (T, n, len(B)))
        for j in range(14): print('  %-4s %-24s plateau %6.2f  recent %6.2f  diff %+6.2f  p=%.3f' % ('me' if j < 7 else 'opp', NM[j % 7], b[j], o[j], o[j]-b[j], p[j]))
        for nm, k in (('me', 0), ('opp', 7)):
            fb, cb, ob = b[k+1]/100, b[k+2], b[k+3]; fn, cn, on = o[k+1]/100, o[k+2], o[k+3]
            freq = (fn-fb)*((cb+cn)/2-(ob+on)/2); ch = (cn-cb)*(fb+fn)/2; ot = (on-ob)*(1-(fb+fn)/2)
            print('  split %-4s total %+.3f = fewer chances %+.3f | better on chances %+.3f | better on other moves %+.3f' % (nm, freq+ch+ot, freq, ch, ot))
    if len(sys.argv) > 1:
        print('\nPanel tiers, T=.15, players within 100')
        R = {}
        for f in panel_files():
            for h, t in games(f):
                try: a, b = int(h['WhiteElo']), int(h['BlackElo'])
                except (KeyError, ValueError): continue
                if abs(a-b) > 100: continue
                v = vec(0, seq(t), .15)
                for e, w in ((a, v[:5]), (b, v[5:])): R.setdefault(e//100*100, []).append(w)
        for k in sorted(R):
            if len(R[k]) < 400: continue
            a = np.sum(R[k], 0); print('  %d n=%d chances %.2f%% loss on chance %.2f other %.2f punished %.1f%%' % (k, len(R[k]), 100*a[0]/(a[0]+a[2]), 100*a[1]/a[0], 100*a[3]/a[2], 100*a[4]/a[0]))
