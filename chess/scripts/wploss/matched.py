#!/usr/bin/env python3
"""Why did opponents' loss fall? (1) match plateau games to recent ones on opponent rating, time control,
colour/opening; (2) same-rating loss over time, own opponents by period and panel Sep 2025 vs Sep 2026
(rating deflation would show as lower loss at a fixed rating). Exploratory."""
import os, re
import numpy as np
from common import own_files, panel_files, games, sides
from punish import seq
rng = np.random.default_rng(23)
def fam(h, me):
    o = h.get('Opening', '')
    if me == 0: return 'W-London' if 'London' in o or 'Bf4' in o else 'W-other'
    return 'B-Caro' if 'Caro' in o else 'B-Englund' if 'Englund' in o else 'B-other'
G = {}
for f in own_files():
    for h, t in games(f):
        me = 0 if h['White'] == 'jamorgan' else 1
        try: eo = int(h['BlackElo' if me == 0 else 'WhiteElo'])
        except (KeyError, ValueError): continue
        L = seq(t); a, b = L[me::2], L[1-me::2]
        ck = [int(x[0])*3600+int(x[1])*60+int(x[2]) for x in re.findall(r'%clk (\d+):(\d+):(\d+)', t)]
        o = ck[1-me::2]; m = ck[me::2]
        G[h['GameId']] = dict(d=h['UTCDate'], eo=eo, tc=h['TimeControl'], fam=fam(h, me), me=(sum(a), len(a)), op=(sum(b), len(b)),
            opn=h['Black' if me == 0 else 'White'], ply=len(L), c25=(m[24], o[24]) if len(m) > 24 and len(o) > 24 else None)
G = list(G.values()); P = [g for g in G if '2025.04.01' <= g['d'] <= '2026.09.02']; N = [g for g in G if g['d'] >= '2026.11.07']
def r(X, w, k): return 100*sum(a*g[k][0] for a, g in zip(w, X))/sum(a*g[k][1] for a, g in zip(w, X))
def weights(B, A, key):
    ca, cb = {}, {}
    for g in A: ca[key(g)] = ca.get(key(g), 0)+1
    for g in B: cb[key(g)] = cb.get(key(g), 0)+1
    return np.array([ca.get(key(g), 0)/cb[key(g)] for g in B]), sum(v for k, v in ca.items() if k in cb)/len(A)
bn = lambda g: min(max(g['eo']//50, 24), 31)
def test(tag, key, A=N, B=P, n=2000):
    w, cov = weights(B, A, key); res = []
    for k in ('me', 'op'):
        o = r(A, np.ones(len(A)), k); b = r(B, w, k)
        # stratified permutation
        S = {}
        al = A+B; lab = np.r_[np.ones(len(A)), np.zeros(len(B))]
        for i, g in enumerate(al): S.setdefault(key(g), []).append(i)
        L = np.array([g[k][0] for g in al]); M = np.array([g[k][1] for g in al], float); W = np.r_[np.ones(len(A)), w]; q = []
        ix = [np.array(v) for v in S.values()]
        W2 = np.zeros(len(al))
        for _ in range(n):
            l = lab.copy()
            for v in ix: l[v] = rng.permutation(lab[v])
            wt = np.where(l == 1, 1.0, 0.0)
            for v in ix:
                na = l[v].sum(); nb = len(v)-na
                if nb: W2[v] = na/nb
            c = np.where(l == 0, W2, 0)
            q.append(100*((wt*L).sum()/(wt*M).sum()-(c*L).sum()/(c*M).sum()))
        res.append('%s %.2f vs %.2f (%+.2f, p=%.4f)' % (k, o, b, o-b, np.mean(np.abs(q) >= abs(o-b))))
    print('%-38s cover %.0f%%  ' % (tag, 100*cov), ' | '.join(res))
print('Recent vs plateau reweighted to recent mix')
test('unmatched', lambda g: 0); test('opp rating (50-pt bins)', bn); test('time control', lambda g: g['tc'])
test('rating x tc', lambda g: (bn(g), g['tc'])); test('rating x tc x opening family', lambda g: (bn(g)//2, g['tc'], g['fam']))
P32 = [g for g in P if g['tc'] == '180+2' and 1350 <= g['eo'] < 1500]; N32 = [g for g in N if g['tc'] == '180+2' and 1350 <= g['eo'] < 1500]
print('plain subset 3+2, opp 1350-1499:', len(N32), len(P32)); test('  that subset, rating bins', bn, N32, P32)
for s, X in (('plateau', P32), ('recent', N32)):
    c = np.array([g['c25'] for g in X if g['c25']]); print('  %s clock at move 25 me %.0f opp %.0f; plies %.0f; distinct opponents %d/%d' % (s, *c.mean(0), np.mean([g['ply'] for g in X]), len({g['opn'] for g in X}), len(X)))
print('\nSame-rating loss by period, reweighted to recent rating x tc mix')
for a, b in (('2025.04', '2025.07'), ('2025.07', '2026.01'), ('2026.01', '2026.05'), ('2026.05', '2026.08'), ('2026.08', '2026.09.03'), ('2026.09.03', '2026.10.05'), ('2026.10.05', '2026.11.07'), ('2026.11.07', '2026.11.25'), ('2026.11.25', '2027')):
    X = [g for g in G if a <= g['d'] < b]; w, c = weights(X, N, lambda g: (bn(g)//2, g['tc'])); 
    if c < .8: print('  %s-%s n=%d skipped: covers only %.0f%% of the recent mix' % (a, b, len(X), 100*c)); continue
    bs = []
    for _ in range(400):
        i = rng.integers(0, len(X), len(X)); Y = [X[j] for j in i]; bs.append(r(Y, w[i], 'op'))
    print('  %s-%s n=%d cover %.0f%% me %.2f opp %.2f [%.2f, %.2f]' % (a, b, len(X), 100*c, r(X, w, 'me'), r(X, w, 'op'), *np.percentile(bs, [2.5, 97.5])))
print('\nPanel at the same rating, Sep 2025 vs Sep 2026 (players within 100; opponents only = not selected)')
R = {}
for f in panel_files():
    mo = os.path.basename(f).split('_')[1]
    for x in sides(f):
        if abs(x[2]-x[3]) <= 100 and 1200 <= x[2] < 1800: R.setdefault(mo, {}).setdefault((x[1] == 'OPP', x[2]//100*100, x[4]), []).append((x[5], x[6]))
for opp in (True, False):
    ks = [k for k in R['2509'] if k[0] == opp and k in R['2609']]; W = {k: sum(b for _, b in R['2609'][k])+sum(b for _, b in R['2509'][k]) for k in ks}
    f = lambda D: 100*sum(W[k]*D[k][:, 0].sum()/D[k][:, 1].sum() for k in ks)/sum(W.values())
    D = {m: {k: np.array(R[m][k], float) for k in ks} for m in R}; o = f(D['2609'])-f(D['2509'])
    bs = [f({k: v[rng.integers(0, len(v), len(v))] for k, v in D['2609'].items()})-f({k: v[rng.integers(0, len(v), len(v))] for k, v in D['2509'].items()}) for _ in range(500)]
    print(' ', 'opponents' if opp else 'panel players', 'Sep25 %.3f Sep26 %.3f diff %+.3f [%.3f, %.3f]' % (f(D['2509']), f(D['2609']), o, *np.percentile(bs, [2.5, 97.5])))
