#!/usr/bin/env python3
"""Does clock use explain the fall in opponents' loss (3+2, plateau vs since Nov 7)? The recent-vs-plateau
difference is re-estimated as clock controls are added; game-clustered 95% intervals. Exploratory."""
import re
import numpy as np
from common import own_files, games
from punish import seq
from clockpanel import CK
def ols2(T, cols):
    """recent-vs-plateau coefficient (T: col0 game, col1 loss, col3 recent) with nuisance columns"""
    X = np.column_stack([np.ones(len(T)), T[:, 3]]+list(cols)); y = T[:, 1]; A = np.linalg.pinv(X.T@X); b = A@(X.T@y); e = y-X@b
    _, g = np.unique(T[:, 0], return_inverse=True); M = np.column_stack([np.bincount(g, X[:, q]*e) for q in range(X.shape[1])]); V = A@(M.T@M)@A
    return '%+.3f ± %.3f' % (b[1], 1.96*V[1, 1]**.5)
def main():
    R = []
    for f in own_files():
        for h, t in games(f):
            d = h['UTCDate']
            if h['TimeControl'] != '180+2' or not ('2025.04.01' <= d <= '2026.09.02' or d >= '2026.11.07'): continue
            me = 0 if h['White'] == 'jamorgan' else 1; L = seq(t); c = [int(a)*3600+int(b)*60+int(x) for a, b, x in CK.findall(t)]
            if len(c) < len(L): continue
            elo = int(h['WhiteElo' if me else 'BlackElo']); g = len(R) and R[-1][0]+1
            for i in range(3, len(L)):
                # loss, side(0 me,1 opp), recent, move, mover clock, other clock, other's last spend, opp elo
                R.append((g, 100*L[i], int(i % 2 != me), d >= '2026.11.07', i//2+1, c[i-2], c[i-1], c[i-3]-c[i-1]+2, elo, L[i-1] >= .15))
    D = np.array(R, float)
    B = lambda x, e: [(np.digitize(x, e) == k)*1. for k in range(1, len(e)+1)]
    def run(T, blocks):
        X = np.column_stack([np.ones(len(T)), T[:, 3]]+[c for b in blocks for c in b]); y = T[:, 1]; A = np.linalg.pinv(X.T@X); b = A@(X.T@y); e = y-X@b
        _, g = np.unique(T[:, 0], return_inverse=True); M = np.column_stack([np.bincount(g, X[:, q]*e) for q in range(X.shape[1])]); V = A@(M.T@M)@A
        return '%+.3f ± %.3f' % (b[1], 1.96*V[1, 1]**.5), b
    for s, n in ((1, 'opponents'), (0, 'Justin')):
        T = D[D[:, 2] == s]; mv = B(T[:, 4], [7, 13, 19, 26, 36, 46]); E = [10, 20, 30, 60, 120]
        elo = [(T[:, 8]-1400)/100]; own, oth, sp = B(T[:, 5], E), B(T[:, 6], E), B(T[:, 7], [3, 6, 11, 21])
        print(n, len(T)); 
        for k, b in (('move number', [mv]), ('+ opponent rating', [mv, elo]), ("+ mover's clock", [mv, elo, own]), ("+ other side's clock", [mv, elo, own, oth]), ("+ other side's last think", [mv, elo, own, oth, sp]), ('+ just given a chance', [mv, elo, own, oth, sp, [T[:, 9]]])): print('   recent vs plateau, %-26s %s' % (k, run(T, b)[0]))
        _, b = run(T, [mv, elo, own, oth, sp]); print('   loss by OTHER side clock vs <10s:', np.round(b[14:19], 2), ' by other side last think (3-5,6-10,11-20,21+ vs 0-2):', np.round(b[19:23], 2))
    for a, b, n in (('2026.11.05', '2026.11.24', 'fast spell'), ('2026.11.25', '2027', 'slower again')):
        x = []
        for f in own_files():
            for h, t in games(f):
                if h['TimeControl'] == '180+2' and a <= h['UTCDate'] <= b: me = 0 if h['White'] == 'jamorgan' else 1; L = seq(t)[1-me::2]; x.append((sum(L), len(L)))
        x = np.array(x); print(n, len(x), 'opponents loss %.2f' % (100*x[:, 0].sum()/x[:, 1].sum()))
if __name__ == '__main__': main()
