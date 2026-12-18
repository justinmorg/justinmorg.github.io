#!/usr/bin/env python3
"""Two date ranges of Justin's games: own loss, opponents' loss, gap, and the gap adjusted for
opponent strength. Game-level permutation, two-sided. Usage:
  compare.py FROM TO [--base 2025.04.01 2026.09.02] [--slope 0.132]   (UTC dates, inclusive)
Why adjust: matchmaking keeps opponents at his rating, so the raw gap stays near zero even if he
improves. slope = panel loss per 100 rating points (tiers.py), treated as known."""
import argparse
import numpy as np
from common import load, own_files
ap = argparse.ArgumentParser(); ap.add_argument('start'); ap.add_argument('end')
ap.add_argument('--base', nargs=2, default=['2025.04.01', '2026.09.02'])
ap.add_argument('--slope', type=float, default=0.132); ap.add_argument('--n', type=int, default=20000)
a = ap.parse_args()
G = {}
for r in load(own_files()):
    G.setdefault(r[0], {})['me' if r[1] == 'jamorgan' else 'op'] = r
G = [g for g in G.values() if len(g) == 2]
def arr(s, e):
    out = []
    for g in G:
        m, o = g['me'], g['op']
        if s <= m[9] <= e:
            out.append([m[5], m[6], o[5], o[6], (o[2] - 1400) / 100 * a.slope / 100 * o[6], m[2], o[2], m[7], m[8]])
    return np.array(out)
N, B = arr(a.start, a.end), arr(*a.base)
def st(M):
    s = M.sum(0); me, op = 100 * s[0] / s[1], 100 * s[2] / s[3]
    return np.array([me, op, me - op, me - op - 100 * s[4] / s[3], 100 * s[7] / s[8]])
A = np.r_[N, B]; n = len(N); rng = np.random.default_rng(23); obs = st(N) - st(B); q = []
for _ in range(a.n):
    i = rng.permutation(len(A)); q.append(st(A[i[:n]]) - st(A[i[n:]]))
q = np.array(q)
print('games %d vs %d; my Elo %.0f vs %.0f; opp Elo %.0f vs %.0f' % (n, len(B), N[:, 5].mean(), B[:, 5].mean(), N[:, 6].mean(), B[:, 6].mean()))
for j, k in enumerate(['my loss', 'opponents loss', 'gap', 'gap, opp-strength adjusted', 'my big errors %']):
    print('%-28s %.3f vs %.3f  diff %+.3f  sd %.3f  p=%.4f' % (k, st(N)[j], st(B)[j], obs[j], q[:, j].std(), (np.sum(abs(q[:, j]) >= abs(obs[j]))+1)/(a.n+1)))
