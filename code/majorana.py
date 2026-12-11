"""v277 (see majorana_predeclared.md)."""
import numpy as np, json, itertools
from scipy.optimize import least_squares
sf=json.load(open('signflip.json')); nm=json.load(open('numass2.json'))['N1']
m_obs=np.sort([nm['m1'],nm['m2'],nm['m3']])          # eV
r_obs=(m_obs[1]**2-m_obs[0]**2)/(m_obs[2]**2-m_obs[0]**2)   # dm21/dm31 ratio
S=np.roll(np.eye(3),1,axis=1)
def circ(a,b): return a*np.eye(3)+b*S+np.conj(b)*S.T
lam=np.array(sf['S2']['eigs']); M=lam.sum()/3; d=sf['S2']['delta_nu']
H=circ(M,M/np.sqrt(2)*np.exp(1j*d))
out={}
# sanity: H's eigenvalues reproduce lambda
ev=np.sort(np.linalg.eigvalsh(H)); out['sanity_max_dev']=float(np.max(np.abs(ev-np.sort(lam))))
out['asymmetry']=float(np.linalg.norm(H-H.T)/np.linalg.norm(H))
def masses_ratio(m):
    m=np.sort(np.abs(m)); return (m[1]**2-m[0]**2)/(m[2]**2-m[0]**2) if m[2]>m[0] else np.nan
# M1: symmetric part, best over all a, Re b (scan) -> can ratio of splittings match?
sv=np.linalg.svd((H+H.T)/2,compute_uv=False); out['M1_sym_part_singular_values']=sv.tolist()
grid=[]
for a in np.linspace(-1,1,401):
    for rb in np.linspace(-1,1,401):
        e=np.linalg.svd(a*np.eye(3)+rb*(S+S.T),compute_uv=False); m=np.sort(e)
        if m[2]>0: grid.append(((m[1]**2-m[0]**2)/(m[2]**2-m[0]**2+1e-300)))
grid=np.array(grid); out['M1']=dict(min_ratio=float(np.nanmin(np.abs(grid[grid>0]))) if np.any(grid>0) else 0.0, ratio_values_seen=sorted(set(np.round(grid,6)))[:5], target_ratio=float(r_obs))
out['M1']['grade']='PASS' if np.any(np.abs(grid-r_obs)<1e-3*r_obs) else 'FAIL'
# M2: H H^T
e2=np.linalg.svd(H@H.T,compute_uv=False); out['M2']=dict(singular_values=sorted(e2.tolist()),ratio=float(masses_ratio(e2)),target=float(r_obs))
out['M2']['grade']='PASS' if abs(out['M2']['ratio']-r_obs)<1e-3*r_obs else 'FAIL'
# M3: M_R = circulant(c, e) complex; fit m_nu = H M_R^-1 H^T to the three masses (up to scale): parameters c (real), e (complex) -> 3 real
def resid(p):
    c,er,ei=p; MR=c*np.eye(3)+(er+1j*ei)*S+(er+1j*ei)*S.T   # Majorana M_R must be symmetric: circulant symmetric => b real? use symmetric form
    try: mn=H@np.linalg.inv(MR)@H.T
    except np.linalg.LinAlgError: return [1e3]*3
    s=np.sort(np.linalg.svd(mn,compute_uv=False)); s=s/s[2]
    return [s[0]-m_obs[0]/m_obs[2], s[1]-m_obs[1]/m_obs[2], 0.0]
best=None
for c0,e0 in itertools.product([0.5,1,2,-1],[0.1,0.3,-0.3,0.7]):
    r=least_squares(resid,[c0,e0,0.1],xtol=1e-14,ftol=1e-14)
    if best is None or r.cost<best.cost: best=r
out['M3']=dict(best_params=best.x.tolist(),cost=float(best.cost),fits=bool(best.cost<1e-12),new_real_parameters=3,
               note='symmetric circulant M_R (Majorana requires symmetric); fits only by adding parameters - no prediction')
out['M3']['grade']='FAIL (no prediction; extra parameters)' 
out['M4']='PASS (v269): lambda^2 fit to 1.4e-11; signs unobservable for Dirac'
out['verdict']='circulant points to Dirac' if (out['M1']['grade']=='FAIL' and out['M2']['grade']=='FAIL') else 'see grades'
print(json.dumps(out,indent=1,default=float))
json.dump(out,open('majorana.json','w'),indent=1,default=float)
