# NOT pre-registered. The registered 2x2 Creutz ratio cannot separate a strong Coulomb force from a lock at this coupling.
# Diagnostic: compare chi(2,2) with chi(3,3). Lock (confinement): roughly equal. Coulomb: chi(3,3) much smaller.
import numpy as np, json, sys
src=open('kind.py').read().split('res={}')[0]
src=src.replace('W=np.zeros((3,3))','W=np.zeros((4,4))').replace('for R in (1,2):','for R in (1,2,3):').replace('for T in (1,2):','for T in (1,2,3):').replace('for Tt in (1,2):','for Tt in (1,2,3):').replace('acc=np.zeros((3,3))','acc=np.zeros((4,4))')
src=src.replace("    W=acc/k; return chi(W),float(W[1,1])","    W=acc/k; return W")
exec(src)
def chiR(W,R):
    v=W[R,R]*W[R-1,R-1]/(W[R,R-1]*W[R-1,R]); return float(-np.log(v)) if v>0 else None
out={}
for f in (0,0.05):
    g=np.random.default_rng(77).random(shape)<f; gaps=[tuple(x) for x in np.argwhere(g)]
    for kind,beta in (('su2',2.3),('u1',1.1)):
        W=run(kind,beta,gaps,therm=150,meas=210)
        out[f'{kind}_f{f}']=dict(chi22=chiR(W,2),chi33=chiR(W,3),plaq=float(W[1,1]))
        print(kind,f,out[f'{kind}_f{f}'],file=sys.stderr)
json.dump(out,open('kind_posthoc.json','w'),indent=1); print(json.dumps(out,indent=1))
