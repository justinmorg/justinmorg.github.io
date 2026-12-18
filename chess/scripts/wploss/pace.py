#!/usr/bin/env python3
"""Does a faster player make more errors? Panel player-months: pace trait vs loss, adjusted for rating. Exploratory."""
import re, glob
import numpy as np
from common import panel_files, games
from punish import seq
from clockpanel import CK
def main():
    for tc in ('180+2', '300+0'):
        R = []
        for f in panel_files():
            a = []
            for h, t in games(f):
                if h['TimeControl'] != tc: continue
                s = 1 if h['White'] == 'OPP' else 0
                try: e = int(h['BlackElo' if s else 'WhiteElo'])
                except ValueError: continue
                c = [int(x)*3600+int(y)*60+int(z) for x, y, z in CK.findall(t)][s::2]; L = seq(t)[s::2]
                if len(c) > 24: a.append((c[24], e, sum(L), len(L), sum(L[:12]), min(12, len(L))))
            if len(a) >= 40: a = np.array(a); s = a.sum(0); R.append((a[:, 0].mean(), a[:, 1].mean(), 100*s[2]/s[3], 100*s[4]/s[5], 100*(s[2]-s[4])/(s[3]-s[5])))
        R = np.array(R); X = np.column_stack([np.ones(len(R)), R[:, 1], R[:, 0]/10])
        for j, k in ((2, 'all moves'), (3, 'moves 1-12'), (4, 'moves 13+')):
            b, *_ = np.linalg.lstsq(X, R[:, j], rcond=None); e = R[:, j]-X@b; se = (e@e/(len(R)-3)*np.linalg.inv(X.T@X)[2, 2])**.5
            print(tc, 'player-months', len(R), 'clock at 25: mean %.0f sd %.0f' % (R[:, 0].mean(), R[:, 0].std()), k, 'loss change per +10s left: %+.3f +- %.3f' % (b[2], 1.96*se))
if __name__ == '__main__': main()
