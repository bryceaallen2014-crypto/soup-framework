import numpy as np, json
from wake import run
ks=np.logspace(np.log10(0.004),np.log10(0.1),60)
out={}
for Me in [40,2]:
    R=[]
    for k in ks:
        t=run(Me,0.005,kap=k,N=5000)
        R.append(float(np.linalg.norm(t[-1500:],axis=1).mean()))
    R=np.array(R); lk=np.log(ks); lR=np.log(R)
    p=np.polyfit(lk,lR,2); res=float(np.sqrt(np.mean((lR-np.polyval(p,lk))**2)))
    s=np.gradient(lR,lk); flat=np.abs(s)<0.15
    runs=[];i=0
    while i<len(flat):
        if flat[i]:
            j=i
            while j<len(flat) and flat[j]: j+=1
            if j-i>=3: runs.append(float(np.median(R[i:j])))
            i=j
        else: i+=1
    out[Me]=dict(R=R.round(3).tolist(),res=res,plateaus=runs)
    print(Me,"res",round(res,4),"plateaus",[round(x,3) for x in runs])
r=out[40]['res']/out[2]['res']; L=sorted(out[40]['plateaus']); sp=np.diff(L)
P1=r>=3; P2=len(L)>=2 and all(0.35<=x<=0.65 for x in sp); C1=len(out[2]['plateaus'])==0
print("ratio",round(r,2),"spacings",sp.round(3),"P1",P1,"P2",P2,"C1",C1)
out['verdict']=dict(ratio=r,spacings=sp.tolist(),P1=bool(P1),P2=bool(P2),C1=bool(C1))
json.dump(out,open('wake_results.json','w'),indent=1)
