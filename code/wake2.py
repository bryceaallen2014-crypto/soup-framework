import numpy as np, json
from scipy.signal import find_peaks
from wake import run
ks=np.logspace(np.log10(0.004),np.log10(0.1),60)
bins=np.arange(0.2,3.0001,0.02); res={}
for Me in [40,2]:
    r=np.concatenate([np.linalg.norm(run(Me,0.005,kap=k,N=5000)[-1500:],axis=1) for k in ks])
    h,_=np.histogram(r,bins,density=True); hs=np.convolve(h,np.ones(3)/3,'same')
    p,_=find_peaks(hs,prominence=0.10*hs.max()); c=(bins[:-1]+0.01)[p]
    res[Me]=dict(peaks=c.round(3).tolist(),hist=hs.round(4).tolist()); print(Me,c.round(3),np.diff(c).round(3))
c=np.array(res[40]['peaks']); Q1=len(c)>=3 and all(0.35<=d<=0.65 for d in np.diff(c)); Q2=len(res[2]['peaks'])<len(c)
print("Q1",Q1,"Q2",Q2); res['verdict']=dict(Q1=bool(Q1),Q2=bool(Q2))
json.dump(res,open('wake2_results.json','w'))
