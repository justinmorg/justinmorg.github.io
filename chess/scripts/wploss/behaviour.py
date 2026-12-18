#!/usr/bin/env python3
"""What does Justin do differently since Nov 7 2026 against the plateau? Wide exploratory scan, 3+2 only.
Every row: plateau | Sep 3 - Nov 6 | Nov 7 - 24 | Nov 25 on, with a game-level permutation p for the
two recent spells pooled against the plateau, and the same row for opponents. Many rows: read the p values
against the Benjamini-Hochberg mark (*), and want both recent spells on the same side of the plateau."""
import io, os, re, sys
from datetime import datetime, timedelta
from multiprocessing import Pool
import numpy as np, chess, chess.pgn
from common import own_files, games
from punish import seq
from clockpanel import CK
VAL = {1: 100, 2: 300, 3: 300, 4: 500, 5: 900, 6: 10000}
def see(b, sq, side):
    """best material result for side of capturing on sq (least valuable attacker first)"""
    p = b.piece_at(sq)
    if not p: return 0
    best = None
    for a in b.attackers(side, sq):
        if best is None or VAL[b.piece_at(a).piece_type] < VAL[b.piece_at(best).piece_type]: best = a
    if best is None: return 0
    if b.piece_at(best).piece_type == 6 and b.attackers(not side, sq): return 0
    c = b.copy(stack=False); v = VAL[p.piece_type]; q = c.remove_piece_at(best); c.set_piece_at(sq, q)
    return max(0, v-see(c, sq, not side))
def loose(b, side):
    """most material 'side' could win right now by one capture sequence"""
    return max([see(b, s, side) for s in chess.SquareSet(b.occupied_co[not side]) if b.attackers(side, s) and b.piece_type_at(s) != 6] or [0])
def one(f):
    out = []
    for h, t in games(f):
        if h['TimeControl'] != '180+2' or h['UTCDate'] < '2025.04.01': continue
        g = chess.pgn.read_game(io.StringIO(t)); L = seq(t); c = [int(a)*3600+int(b)*60+int(x) for a, b, x in CK.findall(t)]
        if len(c) < len(L) or len(L) < 10: continue
        mvs = list(g.mainline_moves())[:len(L)]; b = g.board(); me = h['White'] == 'jamorgan'
        evs = [0]+[None]*len(L); r = []
        E = re.findall(r'\[%eval ([^\]]+)\]', t)
        ev = [0.0]+[(-10000 if '-' in e else 10000) if e[0] == '#' else float(e)*100 for e in E]
        castled = {True: 99, False: 99}; qoff = 99
        for i, m in enumerate(mvs):
            w = b.turn; s = 1 if w else -1; pc = b.piece_at(m.from_square); cap = b.is_capture(m); chk = b.gives_check(m); n = i//2+1
            big = L[i] >= .15; kind = 0
            if b.is_castling(m): castled[w] = n
            if big or i % 2 == (0 if me else 1):
                pre_threat = 0; avail = 0
            if big:
                avail = loose(b, w)
                b.push(chess.Move.null()) if not b.is_check() else None
                pre_threat = loose(b, not w) if b.turn != w else 0
                if b.turn != w: b.pop()
            got = see(b, m.to_square, w) if cap else 0
            b.push(m)
            if big:
                hang = loose(b, not w); mate = s*ev[i+1] <= -9999
                if mate and s*ev[i] > -9999: kind = 1                       # allows mate
                elif hang >= 200 and hang > (VAL[b.piece_type_at(m.to_square)] if False else 0) and not (cap and got >= hang): kind = 2 if pre_threat >= 200 else 3   # standing threat / created
                elif avail >= 200 and got < avail: kind = 4                # left free material
                elif i and L[i-1] >= .15: kind = 5                          # other missed chance
                else: kind = 6                                              # none of these
            if qoff == 99 and not b.queens: qoff = n
            sp = (c[i-2] if i > 1 else 180)-c[i]+2
            ahead = s*ev[i]
            r.append((w == me, n, L[i], kind, sp, cap, chk, pc.piece_type, ahead, bin(b.occupied).count('1'), i > 0 and L[i-1] >= .15, c[i-2] if i > 1 else 180))
        d = datetime.strptime(h['UTCDate']+h['UTCTime'], '%Y.%m.%d%H:%M:%S')
        d -= timedelta(hours=5 if (d.month, d.day) > (3, 8) and (d.month, d.day) < (11, 1) else 6)
        sc = .5 if '1/2' in h['Result'] else float((h['Result'] == '1-0') == me)
        out.append(dict(id=h['GameId'], d=d, me=me, sc=sc, r=np.array(r, float), castle=(castled[me], castled[not me]), qoff=qoff, opn=h.get('Opening', ''), eco=h.get('ECO', ''), term=h.get('Termination', ''), first=' '.join(m.uci() for m in mvs[:6]), mate=b.is_checkmate()))
    return out
def feats(g):
    """name -> (num, den) per game; sides 1=me 0=opp"""
    F = {}; r = g['r']
    for s, tag in ((1, 'me'), (0, 'op')):
        x = r[r[:, 0] == s]; n = len(x); m = x[:, 1]; P = lambda nm, a, b: F.__setitem__((nm, tag), (float(a), float(b)))
        P('loss/move x100', 100*x[:, 2].sum(), n)
        for a, b, nm in ((1, 12, '1-12'), (13, 25, '13-25'), (26, 99, '26+')): k = (m >= a) & (m <= b); P('loss x100, moves '+nm, 100*x[k, 2].sum(), k.sum())
        for k, nm in ((1, 'allowed mate'), (2, 'ignored a standing threat'), (3, 'move itself hung something'), (4, 'left free material'), (5, 'other missed chance'), (6, 'none of these (judgement)')): P('big error /100: '+nm, 100*(x[:, 3] == k).sum(), n)
        for a, b, nm in ((-99, 2, '0-2s'), (3, 9, '3-9s'), (10, 999, '10s+')): k = (x[:, 4] >= a) & (x[:, 4] <= b) & (m > 2); P('share of moves taking '+nm, 100*k.sum(), (m > 2).sum()); P('loss x100 on moves taking '+nm, 100*x[k, 2].sum(), k.sum())
        k = (x[:, 8] >= 300) & (m > 8); P('seconds/move when +3 or better', np.clip(x[k, 4], 0, 60).sum(), k.sum()); P('loss x100 when +3 or better', 100*x[k, 2].sum(), k.sum())
        k = (np.abs(x[:, 8]) < 100) & (m > 8); P('seconds/move when level', np.clip(x[k, 4], 0, 60).sum(), k.sum()); P('loss x100 when level', 100*x[k, 2].sum(), k.sum())
        k = x[:, 10] == 1; P('seconds on the reply to a mistake', np.clip(x[k, 4], 0, 60).sum(), k.sum())
        P('captures % of moves', 100*x[:, 5].sum(), n); P('checks % of moves', 100*x[:, 6].sum(), n)
        k = (m >= 8) & (m <= 30)
        for p, nm in ((1, 'pawn'), (5, 'queen'), (6, 'king')): P(nm+' moves % (m8-30)', 100*(x[k, 7] == p).sum(), k.sum())
        P('castled by move 10 %', 100*(g['castle'][0 if s else 1] <= 10), 1); P('never castled %', 100*(g['castle'][0 if s else 1] == 99), 1)
        F.setdefault(('reached +3 %', tag), (100.*(x[m > 8, 8] >= 300).any(), 1.))
    for nm, v in (('score %', 100*g['sc']), ('plies', len(r)), ('men left at move 20', None), ('queens off by move 25 %', 100*(g['qoff'] <= 25)), ('White %', 100*g['me'])):
        if v is None: z = r[r[:, 1] == 20]; F[nm, 'me'] = (z[-1, 9], 1) if len(z) else (0, 0)
        else: F[nm, 'me'] = (float(v), 1.)
    if F['reached +3 %', 'me'][0]: F['converted after +3 (score %)', 'me'] = (100*g['sc'], 1.)
    if g['sc'] == 0: F['lost on time, % of losses', 'me'] = (100.*(g['term'] == 'Time forfeit'), 1.); F['resigned, % of losses', 'me'] = (100.*(g['term'] == 'Normal' and not g['mate']), 1.)
    # session
    F['game no. in session', 'me'] = (g['k'], 1.); F['session of 5+ games: share of games %', 'me'] = (100.*(g['ks'] >= 5), 1.); F['games that day', 'me'] = (g['day'], 1.); F['played after 10pm %', 'me'] = (100.*(g['d'].hour >= 22 or g['d'].hour < 4), 1.); F['started within 2 min of a loss %', 'me'] = (100.*g['tilt'], 1.)
    return F
def load():
    with Pool(2) as P: G = [g for o in P.map(one, own_files()) for g in o]
    G = sorted({g['id']: g for g in G}.values(), key=lambda g: g['d']); sess = []; prev = None
    for g in G:
        dur = np.clip(g['r'][:, 4], 0, 180).sum(); g['end'] = g['d']+timedelta(seconds=float(dur))
        if prev is None or (g['d']-prev['end']).total_seconds() > 1800: sess.append([])
        g['tilt'] = prev is not None and prev['sc'] == 0 and (g['d']-prev['end']).total_seconds() < 120
        sess[-1].append(g); g['k'] = len(sess[-1]); prev = g
    for s in sess:
        for g in s: g['ks'] = len(s)
    dd = {}
    for g in G: dd[g['d'].date()] = dd.get(g['d'].date(), 0)+1
    for g in G: g['day'] = dd[g['d'].date()]
    return G
if __name__ == '__main__':
    G = load(); per = lambda g: 0 if g['d'] < datetime(2026, 9, 3) else 1 if g['d'] < datetime(2026, 11, 7) else 2 if g['d'] < datetime(2026, 11, 25) else 3
    pr = np.array([per(g) for g in G]); FS = [feats(g) for g in G]; keys = []
    for f in FS:
        for k in f:
            if k not in keys: keys.append(k)
    A = np.array([[f.get(k, (0, 0)) for k in keys] for f in FS]); print('games', np.bincount(pr))
    rt = lambda M: M[:, :, 0].sum(0)/np.maximum(M[:, :, 1].sum(0), 1e-9)
    R = [rt(A[pr == k]) for k in range(4)]; rec = pr >= 2; use = np.flatnonzero((pr == 0) | rec); o = rt(A[rec])-R[0]; rng = np.random.default_rng(23); q = np.zeros(len(keys)); n = rec.sum(); NP = 4000
    U = A[use]; tot = U.sum(0); hit = np.zeros(len(keys))
    for _ in range(NP): i = rng.choice(len(U), n, False); a = U[i].sum(0); r = tot-a; hit += np.abs(a[:, 0]/np.maximum(a[:, 1], 1e-9)-r[:, 0]/np.maximum(r[:, 1], 1e-9)) >= np.abs(o)-1e-12
    p = (hit+1)/(NP+1); mine = [i for i, k in enumerate(keys) if k[1] == 'me']; ps = np.sort(p[mine]); m = len(mine); ok = ps <= .05*np.arange(1, m+1)/m; cut = ps[ok].max() if ok.any() else 0
    for i in mine:
        k = keys[i]; j = keys.index((k[0], 'op')) if (k[0], 'op') in keys else None
        print('%-44s %7.2f | %7.2f | %7.2f | %7.2f  p=%.4f%s %s' % (k[0], R[0][i], R[1][i], R[2][i], R[3][i], p[i], '*' if p[i] <= cut else ' ', '' if j is None else '   opp %.2f -> %.2f p=%.3f' % (R[0][j], rt(A[rec])[j], p[j])))
    def fam(g):
        u, o = g['first'].split(), g['opn']
        if g['me']: return 'W London' if 'c1f4' in u or 'London' in o else 'W other'
        if u[0] == 'e2e4': return 'B Caro '+('Exchange' if 'Exchange' in o else 'Advance' if 'Advance' in o else 'other') if 'Caro' in o else 'B e4 other'
        return 'B Englund' if u[0] == 'd2d4' and u[1] == 'e7e5' else 'B d4 other' if u[0] == 'd2d4' else 'B other'
    print('\nopening family: share of games %, own loss x100, plateau -> since Nov 7'); fa = np.array([fam(g) for g in G]); i0 = keys.index(('loss/move x100', 'me'))
    for f in sorted(set(fa)):
        a, b = A[(pr == 0) & (fa == f)], A[rec & (fa == f)]
        if len(b) > 4: print('  %-18s %4.1f -> %4.1f   loss %.2f -> %.2f (n=%d, %d)' % (f, 100*len(a)/(pr == 0).sum(), 100*len(b)/rec.sum(), rt(a)[i0], rt(b)[i0], len(a), len(b)))
    print('\nown loss by game number in session, plateau | since Nov 7')
    for a, b in ((1, 1), (2, 3), (4, 6), (7, 99)): z = np.array([a <= g['k'] <= b for g in G]); print('  %d-%d: %.2f (%d) | %.2f (%d)' % (a, b, rt(A[z & (pr == 0)])[i0], (z & (pr == 0)).sum(), rt(A[z & rec])[i0], (z & rec).sum()))
