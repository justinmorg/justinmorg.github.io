#!/usr/bin/env python3
"""When did Justin's time use change? 3+2, Sep 3 - Nov 24 2026 (F block; the Nov 25+ games are shown but not
used to locate the change). Single change point per measure by least squares on games, p by shuffling whole days
(max statistic, so the search over dates is paid for), location interval by day-block bootstrap. Exploratory."""
import re
from datetime import datetime, timedelta
import numpy as np
from common import own_files, games
from punish import seq
from clockpanel import CK
rng = np.random.default_rng(23)
def local(h):
    d = datetime.strptime(h['UTCDate']+h['UTCTime'], '%Y.%m.%d%H:%M:%S')
    return d-timedelta(hours=5 if d < datetime(2026, 11, 1, 7) and d > datetime(2026, 3, 8, 8) else 6)
def load():
    G = {}
    for f in own_files():
        for h, t in games(f):
            if h['TimeControl'] != '180+2' or h['UTCDate'] < '2026.09.03': continue
            me = 0 if h['White'] == 'jamorgan' else 1
            c = [int(a)*3600+int(b)*60+int(x) for a, b, x in CK.findall(t)]; m, o = c[me::2], c[1-me::2]; L = seq(t)[me::2]
            if len(m) < 12: continue
            sp = np.clip([a-b+2 for a, b in zip([180]+m, m)], 0, 90).astype(float); so = np.clip([a-b+2 for a, b in zip([180]+o, o)], 0, 90).astype(float)
            n25 = len(m) > 24 and len(o) > 24
            G[h['GameId']] = dict(d=local(h), clk12=m[11], open=sp[1:12].mean(), mid=sp[12:25].mean() if len(m) > 24 else np.nan, clk25=m[24] if n25 else np.nan, opp25=o[24] if n25 else np.nan,
                long25=(sp[1:25] >= 10).sum() if len(m) > 24 else np.nan, med=np.median(sp[1:25]), oppopen=so[1:12].mean(), loss=100*sum(L)/len(L), me=me, hour=local(h).hour)
    return sorted(G.values(), key=lambda g: g['d'])
def best(y, day, days, mn=30):
    """max reduction in SS over splits between days; returns stat, index of first 'after' day"""
    s = np.array([y[day == k].sum() for k in days]); n = np.array([(day == k).sum() for k in days]); cs, cn = np.cumsum(s)[:-1], np.cumsum(n)[:-1]; S, N = s.sum(), n.sum()
    ok = (cn >= mn) & (N-cn >= mn); v = np.where(ok, (cs-cn*S/N)**2*N/np.maximum(cn*(N-cn), 1), -1); j = int(v.argmax()); return v[j], j+1
if __name__ == '__main__':
    G = load(); F = [g for g in G if g['d'] < datetime(2026, 11, 25)]; print('games', len(F), 'later', len(G)-len(F))
    for k, nm in (('clk12', 'clock at move 12'), ('open', 'sec/move 2-12'), ('mid', 'sec/move 13-25'), ('clk25', 'clock at move 25'), ('long25', '10s+ thinks by m25'), ('med', 'median sec/move 2-25'), ('oppopen', 'OPPONENT sec/move 2-12'), ('opp25', 'OPPONENT clock at 25'), ('loss', 'loss per move')):
        X = [(g['d'].toordinal(), g[k]) for g in F if not np.isnan(g[k])]; day = np.array([x[0] for x in X]); y = np.array([x[1] for x in X], float); days = np.unique(day); st, j = best(y, day, days)
        blk = [y[day == q] for q in days]; null = []
        for _ in range(3000):
            p = rng.permutation(len(days)); null.append(best(np.concatenate([blk[i] for i in p]), np.concatenate([np.full(len(blk[i]), q) for q, i in enumerate(p)]), np.arange(len(days)))[0])
        loc = []; r1, r2 = np.arange(j), np.arange(j, len(days))
        for _ in range(2000):   # resample days within each side, keep calendar order
            a = np.sort(rng.choice(r1, len(r1))); b = np.sort(rng.choice(r2, len(r2))); ii = np.r_[a, b]; q = np.concatenate([np.full(len(blk[i]), z) for z, i in enumerate(ii)]); jj = best(np.concatenate([blk[i] for i in ii]), q, np.arange(len(ii)))[1]; loc.append(days[ii[min(jj, len(ii)-1)]])
        D = lambda o: datetime.fromordinal(int(o)).strftime('%b %d'); lo, hi = np.percentile(loc, [10, 90], method='nearest')
        print('%-24s first day after change: %s  (80%% %s - %s)  %.1f -> %.1f  p=%.4f' % (nm, D(days[j]), D(lo), D(hi), y[day < days[j]].mean(), y[day >= days[j]].mean(), (np.sum(np.array(null) >= st)+1)/3001))
    print('\nday        n  clk12 open  mid  clk25 opp25 long25 loss  hours')
    for q in sorted({g['d'].toordinal() for g in G if g['d'] >= datetime(2026, 10, 18)}):
        X = [g for g in G if g['d'].toordinal() == q]; f = lambda k: np.nanmean([g[k] for g in X]) if not all(np.isnan(g[k]) for g in X) else np.nan
        print(datetime.fromordinal(q).strftime('%a %b %d'), '%3d  %4.0f %4.1f %4.1f  %4.0f  %4.0f  %4.1f  %4.1f  ' % (len(X), f('clk12'), f('open'), f('mid'), f('clk25'), f('opp25'), f('long25'), f('loss')), ' '.join(str(h) for h in sorted({g['hour'] for g in X})))
    # rolling 30-game means
    y = np.array([g['clk12'] for g in G], float); print('\nrolling 30-game clock at move 12 (every 10 games):', ' '.join('%s:%.0f' % (G[i+29]['d'].strftime('%m/%d'), y[i:i+30].mean()) for i in range(0, len(G)-29, 10)))
