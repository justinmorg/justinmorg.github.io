#!/usr/bin/env python3
"""Date of the accuracy change (Sep 3 - Dec 18 2026), and pace vs loss in the earlier fast spell of May-Aug 2026. Exploratory."""
import re,numpy as np
from datetime import datetime
from changepoint import *
from common import own_files,games
G=load()
X=np.array([g['loss'] for g in G]); day=np.array([g['d'].toordinal() for g in G]); days=np.unique(day); st,j=best(X,day,days); blk=[X[day==q] for q in days]
null=[best(np.concatenate([blk[i] for i in p]),np.concatenate([np.full(len(blk[i]),q) for q,i in enumerate(p)]),np.arange(len(days)))[0] for p in (rng.permutation(len(days)) for _ in range(3000))]
print('loss change point, Sep 3-Dec 18:',datetime.fromordinal(int(days[j])).date(),X[day<days[j]].mean().round(2),X[day>=days[j]].mean().round(2),'p',np.mean(np.array(null)>=st))
D={}
for f in own_files():
    for h,t in games(f):
        if h['TimeControl']!='180+2' or not '2026.01.01'<=h['UTCDate']<'2026.09.03': continue
        me=0 if h['White']=='jamorgan' else 1; m=[int(a)*3600+int(b)*60+int(x) for a,b,x in CK.findall(t)][me::2]; L=seq(t)[me::2]
        sp=[a-b+2 for a,b in zip([180]+m,m)]
        D[h['GameId']]=(h['UTCDate'],m[24] if len(m)>24 else np.nan,sum(L),len(L),np.mean(sp[1:12]) if len(m)>11 else np.nan)
for n,a,b in(('Jan-Apr','2026.01','2026.05'),('May-Aug','2026.05','2026.09.03')):
    v=np.array([x[1:] for x in D.values() if a<=x[0]<b],float); q=v[:,1]/v[:,2]
    bs=[(lambda i:100*v[i,1].sum()/v[i,2].sum())(rng.integers(0,len(v),len(v))) for _ in range(1000)]
    print(n,len(v),'clk25 %.0f'%np.nanmean(v[:,0]),'open %.1f'%np.nanmean(v[:,3]),'loss %.2f [%.2f,%.2f]'%(100*v[:,1].sum()/v[:,2].sum(),*np.percentile(bs,[2.5,97.5])))
