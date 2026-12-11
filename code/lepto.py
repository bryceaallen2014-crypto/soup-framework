"""v279 (see lepto_predeclared.md)."""
import numpy as np, json
from scipy.linalg import eigh
sf=json.load(open('signflip.json')); lam=np.array(sf['S2']['eigs']); Mc=lam.sum()/3; d=sf['S2']['delta_nu']
S=np.roll(np.eye(3),1,axis=1); P=np.array([[1,0,0],[0,0,1],[0,1,0]],float)
H=Mc*np.eye(3)+Mc/np.sqrt(2)*(np.exp(1j*d)*S+np.exp(-1j*d)*S.T)
Y=H/np.abs(lam).max()                     # Yukawa 1 at heaviest
M=6.1e14; v=174.1; rng=np.random.default_rng(279)
def heavy_basis(MR):
    # real symmetric MR: orthogonal diagonalisation; negative masses -> phase i
    w,O=eigh(MR); K=np.diag([1 if x>0 else 1j for x in w]); return np.abs(w),O@K
def analyse(rel,D):
    MR=M*(P+rel*D); Ms,U=heavy_basis(MR); Yp=Y@U; h=Yp.conj().T@Yp
    G=np.real(np.diag(h))*Ms/(8*np.pi)
    eps=np.zeros(3); cpinv=0.0
    for i in range(3):
        for j in range(3):
            if i==j: continue
            im=np.imag(h[i,j]**2); cpinv=max(cpinv,abs(im)/np.real(h[i,i]*h[j,j]))
            dm=Ms[i]**2-Ms[j]**2
            eps[i]+=im/np.real(h[i,i]*h[j,j])*dm*Ms[i]*G[j]/(dm**2+Ms[i]**2*G[j]**2)
    mt=np.real(np.diag(h))*v**2/Ms*1e9  # eV
    K=mt/1.08e-3; kap=0.3/K**1.16
    return cpinv,float(np.abs(0.0096*np.sum(eps*kap))),eps,mt
cps=[]; best=0
for t in range(300):
    D=rng.normal(size=(3,3)); D=(D+D.T)/2
    for rel in 10.0**np.arange(-16,-0.9,0.25):
        cp,eta,eps,mt=analyse(rel,D); cps.append(cp); best=max(best,eta)
out=dict(L1=dict(max_cp_invariant=float(max(cps)),median_cp_invariant=float(np.median(cps)),grade='PASS' if np.median(cps)>1e-6 else 'FAIL'),
         L2=dict(max_eta_B=float(best),target=6.1e-10,grade='PASS' if best>=6.1e-10 else 'FAIL'))
# diagnostic: is h real in a degenerate-adapted basis? check H^dag H symmetric-structure
hh=Y.conj().T@Y; out['diag_h_imag_max']=float(np.abs(np.imag(hh)).max())
print(json.dumps(out,indent=1)); json.dump(out,open('lepto.json','w'),indent=1)
