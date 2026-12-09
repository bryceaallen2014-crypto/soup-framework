# POST HOC (after L2 failed at q = 0.40): is the shortfall a finite-torus effect? Same worm, L = 96, defect histogram only.
import numpy as np, json
src=open('light.py').read().split('for _ in range(20000)')[0].replace('L=48','L=96')
ns={}; exec(src,ns); worm=ns['worm']; hist=ns['hist']; L=96
for _ in range(40000): worm(False)
for _ in range(300000): worm(True)
G=hist[:,0]/hist.sum()
res={}
for rr in ([3,6,9,12],[3,6,9,12,15,18],[6,12,18,24]):
    r=np.array(rr); res[str(rr)]=float(-np.polyfit(np.log(r),np.log(G[r]),1)[0])
print(res); json.dump(dict(L=96,q_fits=res),open('light_posthoc.json','w'),indent=1)
