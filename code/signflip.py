"""v269 (see signflip_predeclared.md)."""
import numpy as np, json
from scipy.optimize import brentq
r2=np.sqrt(2); rng=np.random.default_rng(269)
lam=lambda d,M=1: M*(1+r2*np.cos(d+2*np.pi*np.arange(3)/3))
# S1
S1=max(abs((lam(d)**2).sum()/lam(d).sum()**2-2/3) for d in rng.uniform(0,2*np.pi,1000))
# phase windows: count negative eigenvalues vs delta in [0, 2pi/3) (pattern repeats)
ds=np.linspace(0,2*np.pi/3,200001)[:-1]; neg=np.array([(lam(d)<0).sum() for d in ds])
edges=ds[np.nonzero(np.diff(neg))[0]+1]
windows=dict(edges=edges.tolist(),neg_counts=sorted(set(neg.tolist())))
# S2: neutrino masses from v266
nu=json.load(open('numass2.json'))['N1']; m=np.array([nu['m1'],nu['m2'],nu['m3']])
s=np.array([-1,1,1])*np.sqrt(m); M=s.sum()/3; c=(s/M-1)/r2  # cos(theta_k) for each state
# find delta and assignment: theta_k = delta + 2pi k/3 for some permutation
best=None
import itertools
for perm in itertools.permutations(range(3)):
    th=[np.arccos(np.clip(c[i],-1,1)) for i in range(3)]
    for signs in itertools.product([1,-1],repeat=3):
        t=np.array([signs[i]*th[i] for i in range(3)])
        # want t[perm[k]] = delta + 2pi k/3 mod 2pi
        ds_=[(t[perm[k]]-2*np.pi*k/3)%(2*np.pi) for k in range(3)]
        spread=np.ptp(np.unwrap(ds_))
        if best is None or spread<best[0]: best=(spread,ds_[0],perm,signs)
dnu=best[1]; resid=np.max(np.abs(lam(dnu,M)[list(np.argsort(best[2]))]-s)/np.abs(s)) if False else None
L=lam(dnu,M); match=sorted(np.abs(L)**2); rel=np.max(np.abs(np.array(match)-np.sort(m))/np.sort(m))
S2=dict(delta_nu=float(dnu),delta_nu_mod=float(dnu%(2*np.pi/3)),spread=float(best[0]),max_rel_mass_err=float(rel),n_negative=int((L<0).sum()),eigs=L.tolist())
# S3 charged leptons
de=0.2222220471; Le=lam(de); S3=dict(delta_e=de,eigs_rel=Le.tolist(),n_negative=int((Le<0).sum()),min_factor=float(Le.min()))
# S4 observation
dd=(S2['delta_nu_mod']-de)%(2*np.pi/3); S4=dict(diff_mod=float(dd),pi_over_12=float(np.pi/12),dev=float(dd-np.pi/12))
out=dict(S1_max_dev=float(S1),windows=windows,S2=S2,S3=S3,S4=S4)
for k,v in out.items(): print(k,v)
json.dump(out,open('signflip.json','w'),indent=1)
