"""How demanding are the positions? Exploratory. For sampled positions (mover to move, moves 5-40,
|eval|<=300cp) evaluate EVERY legal move (Stockfish 16, multipv=all, depth 8)."""
import sys,glob,gzip,random,re,io,json
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(HERE))
import chess,chess.pgn,chess.engine,numpy as np
from multiprocessing import Pool
from hanging import winprob,parse_eval
D=os.path.join(HERE,'..','..','data','')
def texts(fs): 
    for f in fs:
        for t in re.split(r'(?=\[Event )',gzip.open(f,'rt',errors='replace').read()):
            if 'GameId' in t: yield t
def hd(t): return dict(re.findall(r'\[(\w+) "([^"]*)"\]',t))
def pick(ts,who,n,rng):
    ts=list(ts);rng.shuffle(ts);out=[]
    i=0
    while len(out)<n:
        t=ts[i%len(ts)];i+=1
        g=chess.pgn.read_game(io.StringIO(t));h=g.headers;me=(h['White']!='OPP') if who=='panel' else h['White']=='jamorgan'
        prev=0;c=[];b=g.board()
        for nd in g.mainline():
            w=b.turn; ev=parse_eval(nd.comment,w); fm=b.fullmove_number
            s=1 if w else -1
            if w==me and 5<=fm<=40 and abs(prev)<=300 and ev is not None and b.legal_moves.count()>1:
                c.append((b.fen(),nd.move.uci(),s*prev,fm,h['GameId']))
            b.push(nd.move)
            if ev is None: break
            prev=ev
        if c: out.append(rng.choice(c))
    return out
E_=None
def ev(x):
    global E_
    if E_ is None: E_=chess.engine.SimpleEngine.popen_uci(os.environ.get('STOCKFISH_PATH','/home/claude/sf/x/usr/games/stockfish'));E_.configure({'Threads':1,'Hash':32})
    k,(fen,mv,cp,fm,gid)=x;b=chess.Board(fen);r=E_.analyse(b,chess.engine.Limit(depth=8),multipv=b.legal_moves.count())
    v={i['pv'][0].uci():winprob(i['score'].pov(b.turn).score(mate_score=100000)) for i in r if 'pv' in i}
    s=sorted(v.values(),reverse=True);best=s[0]
    q=len(b.pieces(5,True))+len(b.pieces(5,False))
    caps=sum(1 for m in b.legal_moves if b.is_capture(m))
    return k,[best-s[1],sum(best-z<=.05 for z in s),np.mean([best-z>=.15 for z in s]),np.mean([best-z for z in s]),float(q==2),caps,max(0,best-v.get(mv,best)),fm]
if __name__=='__main__':
    rng=random.Random(23);own=sorted(glob.glob(D+'jamorgan*_analyzed.pgn.gz')+glob.glob(D+'pending/*.gz')+glob.glob(D+'postf/*.gz'))
    T=[(t,hd(t)) for t in texts(own)];T=[(t,h) for t,h in T if h.get('TimeControl') in('180+2','300+0')]
    pan=[]
    for t in texts(sorted(glob.glob(D+'panel/ann/*.gz'))):
        h=hd(t)
        try:a,b=int(h['WhiteElo']),int(h['BlackElo'])
        except: continue
        if h['TimeControl'] in('180+2','300+0') and abs(a-b)<=100 and 1300<=(a if h['White']!='OPP' else b)<1500: pan.append(t)
    n=1100
    S={'plateau':pick([t for t,h in T if '2025.04'<=h['UTCDate']<'2026.09.03'],'me',n,rng),'recent':pick([t for t,h in T if h['UTCDate']>='2026.11.07'],'me',n,rng),'panel1300-1499':pick(pan,'panel',n,rng)}
    with Pool(2) as P: R=P.map(ev,[(k,x) for k,v in S.items() for x in v],chunksize=20)

    N=['gap best-2nd','good moves(<=5pts)','share moves losing>=15','mean loss random move','queens on','captures avail','his loss','move no']
    M={k:np.array([r for kk,r in R if kk==k]) for k in S}
    for j,m in enumerate(N): print('%-26s'%m,{k:'%.3f±%.3f'%(v[:,j].mean(),1.96*v[:,j].std()/len(v)**.5) for k,v in M.items()})
