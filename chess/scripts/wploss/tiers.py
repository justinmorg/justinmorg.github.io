#!/usr/bin/env python3
"""Loss per move by rating tier, panel games with the players within 100 points. Exploratory."""
import numpy as np
from common import load, own_files, panel_files
def rate(R):
    a = np.array([r[5:9] for r in R], float).sum(0)
    return 100 * a[0] / a[1], 100 * a[2] / a[3]
def table(R, tag):
    print(tag)
    for lo in range(1000, 2100, 100):
        g = [r for r in R if lo <= r[2] < lo + 100]
        if len(g) >= 60:
            print('  %ds  player-games %6d  loss %.2f  big %.2f%%' % (lo, len(g), *rate(g)))
P = load(panel_files()); O = load(own_files())
E = [r for r in P if abs(r[2] - r[3]) <= 100]
table(E, 'Panel, all'); table([r for r in E if r[4] == '180+2'], 'Panel, 3+2')
table([r for r in O if r[1] != 'jamorgan' and abs(r[2] - r[3]) <= 100], "Justin's opponents")
R = [r for r in E if 1100 <= r[2] < 1900]
c = np.polyfit([r[2] for r in R], [100 * r[5] / r[6] for r in R], 1, w=np.sqrt([r[6] for r in R]))
print('slope per 100 rating points: %.3f' % (100 * c[0]))
