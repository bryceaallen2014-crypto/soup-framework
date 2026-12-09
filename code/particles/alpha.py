import numpy as np, json
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
src=open('flips.py').read().split('# enumerate 6-cycles')[0].replace('L=4','L=10')
exec(src)
N=len(pos); rows=[];cols=[];vals=[]
for a,b,_ in bonds:
    for (i,j,v) in ((a,a,1),(b,b,1),(a,b,-1),(b,a,-1)): rows.append(i);cols.append(j);vals.append(v)
Lap=coo_matrix((vals,(rows,cols)),shape=(N,N)).tocsr()
# unit charge at site 0, compensating uniform background: phi = Lap^-1 (rho - mean)
rho=np.zeros(N); rho[0]=1; rho-=1/N
Lr=Lap+coo_matrix(([1e-9]*N,(range(N),range(N))),shape=(N,N)).tocsr()
phi=spsolve(Lr,rho)
d=(pos-pos[0]+S//2)%S-S//2; r=np.sqrt((d**2).sum(1))
G=phi-phi.mean()
sel=(r>4)&(r<S*0.3)
# G(r) ~ kappa/(4 pi r) + const (torus): fit G = A/r + B
X=np.vstack([1/r[sel],np.ones(sel.sum())]).T; Acoef,Bc=np.linalg.lstsq(X,G[sel],rcond=None)[0]
kappa=4*np.pi*Acoef
alpha_UK1=kappa/(16*np.pi)
need=lambda ainv: (16*np.pi/(kappa*ainv))**2
out=dict(kappa=kappa,alpha_at_U_eq_K=alpha_UK1,alpha_inv_at_U_eq_K=1/alpha_UK1,A1='PASS' if abs(1/alpha_UK1/106-1)<=0.05 else 'FAIL',
 U_over_K_for_106=need(106),U_over_K_for_137=need(137.036),fit_check_residual=float(np.std(G[sel]-(Acoef/r[sel]+Bc))))
print(json.dumps(out,indent=1)); json.dump(out,open('alpha.json','w'),indent=1)
