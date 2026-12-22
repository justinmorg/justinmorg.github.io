#!/usr/bin/env python3
"""Robustness for changepoint.py: drop the Nov 24 finishing rush; first-of-the-change days; same players' pace and
colour/opening mix; how unusual such a shift is in his own history; what kind of thinks went away."""
import re
from datetime import datetime
import numpy as np
from common import own_files, games
from changepoint import load, best, rng, local
from clockpanel import CK
G = load(); F = [g for g in G if g['d'] < datetime(2026, 11, 24)]
def cp(F, k):
    X = [(g['d'].toordinal(), g[k]) for g in F if not np.isnan(g[k])]; day = np.array([x[0] for x in X]); y = np.array([x[1] for x in X], float); days = np.unique(day); st, j = best(y, day, days); blk = [y[day == q] for q in days]
    null = [best(np.concatenate([blk[i] for i in p]), np.concatenate([np.full(len(blk[i]), q) for q, i in enumerate(p)]), np.arange(len(days)))[0] for p in (rng.permutation(len(days)) for _ in range(2000))]
    return datetime.fromordinal(int(days[j])).strftime('%b %d'), y[day < days[j]].mean(), y[day >= days[j]].mean(), (np.sum(np.array(null) >= st)+1)/2001
print('without Nov 24:'); [print('  %-7s %s %.1f -> %.1f p=%.4f' % (k, *cp(F, k))) for k in ('clk12', 'open', 'mid', 'clk25', 'long25')]
A = [g for g in G]; seg = [('Sep 3-Oct 28', datetime(2026, 9, 3), datetime(2026, 10, 29)), ('Oct 29', datetime(2026, 10, 29), datetime(2026, 10, 30)), ('Oct 30-Nov 4', datetime(2026, 10, 30), datetime(2026, 11, 5)), ('Nov 5-15', datetime(2026, 11, 5), datetime(2026, 11, 16)), ('Nov 16-18', datetime(2026, 11, 16), datetime(2026, 11, 19)), ('Nov 19-23', datetime(2026, 11, 19), datetime(2026, 11, 24)), ('Nov 24', datetime(2026, 11, 24), datetime(2026, 11, 25)), ('Nov 25-Dec 10', datetime(2026, 11, 25), datetime(2026, 12, 11)), ('Dec 11-18', datetime(2026, 12, 11), datetime(2026, 12, 20))]
for n, a, b in seg:
    X = [g for g in A if a <= g['d'] < b]; f = lambda k: (np.nanmean([g[k] for g in X]), 1.96*np.nanstd([g[k] for g in X])/max(1, np.sum([not np.isnan(g[k]) for g in X]))**.5)
    print('  %-14s n=%3d  open %.1f±%.1f  mid %.1f±%.1f  clk25 %.0f±%.0f  10s+ %.1f  White %.0f%%' % (n, len(X), *f('open'), *f('mid'), *f('clk25'), f('long25')[0], 100*np.mean([1-g['me'] for g in X])))
# history: clock at 25 in rolling 60-game windows, all 3+2 since Jul 2024
H = {}
for fl in own_files():
    for h, t in games(fl):
        if h['TimeControl'] != '180+2' or h['UTCDate'] < '2024.07.01': continue
        me = 0 if h['White'] == 'jamorgan' else 1; m = [int(a)*3600+int(b)*60+int(x) for a, b, x in CK.findall(t)][me::2]
        if len(m) > 24: H[h['GameId']] = (local(h), m[24])
H = sorted(H.values()); y = np.array([x[1] for x in H], float); w = 60; r = np.convolve(y, np.ones(w)/w, 'valid')
pl = np.array([datetime(2025, 7, 1) <= H[i+w-1][0] < datetime(2026, 9, 3) for i in range(len(r))])
print('rolling %d-game clock at 25: Jul 2025-Aug 2026 mean %.0f min %.0f max %.0f (%s), share of windows >= 95: %.3f' % (w, r[pl].mean(), r[pl].min(), r[pl].max(), H[np.flatnonzero(pl)[r[pl].argmax()]+w-1][0].date(), (r[pl] >= 95).mean()))
q = {}
for d, c in H: q.setdefault('%d-%02d' % (d.year, d.month), []).append(c)
print('by month:', ' '.join('%s:%.0f(%d)' % (k, np.mean(v), len(v)) for k, v in sorted(q.items())))
