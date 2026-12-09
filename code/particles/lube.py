import numpy as np, json
from scipy.integrate import solve_ivp
# --- target: 2-loop SM gauge + 1-loop yt
MZ=91.1876; aem=1/127.95; s2=0.23122
a1=(3/5)*aem/(1-s2)  # GUT-normalised alpha1 = 5/3 alphaY -> alpha1 = (5/3)*aem/cos^2 ; careful:
aY=aem/(1-s2); a1=(5/3)*aY; a2=aem/s2; a3=0.1180
g=[np.sqrt(4*np.pi*a) for a in (a1,a2,a3)]; yt=0.95
b=np.array([41/10,-19/6,-7]); B=np.array([[199/50,27/10,44/5],[9/10,35/6,12],[11/10,9/2,-26]]); cY=np.array([17/10,3/2,2])
def rhs(t,y):
    g1,g2,g3,y_t=y; G=np.array([g1,g2,g3]); k=16*np.pi**2
    dg=G**3/k*b + G**3/k**2*(B@(G**2) - cY*y_t**2)
    dy=y_t/k*(4.5*y_t**2 - 17/20*g1**2 - 9/4*g2**2 - 8*g3**2)
    return list(dg)+[dy]
sol=solve_ivp(rhs,[0,np.log(2.435e18/MZ)],g+[yt],rtol=1e-10)
g1,g2,g3,_=sol.y[:,-1]
aYinv=(5/3)*4*np.pi/g1**2; a2inv=4*np.pi/g2**2; target=aYinv+a2inv
H64=32*np.pi
# --- kappa check on a larger lattice
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
src=open('flips.py').read().split('# enumerate 6-cycles')[0].replace('L=4','L=16')
ns={}; exec(src,ns); pos,bonds,S=ns['pos'],ns['bonds'],ns['S']; N=len(pos)
r_=[];c_=[];v_=[]
for a,bb,_ in bonds:
    for (i,j,v) in ((a,a,1),(bb,bb,1),(a,bb,-1),(bb,a,-1)): r_.append(i);c_.append(j);v_.append(v)
Lap=coo_matrix((v_,(r_,c_)),shape=(N,N)).tocsr()+coo_matrix(([1e-9]*N,(range(N),range(N))),shape=(N,N)).tocsr()
rho=np.zeros(N); rho[0]=1; rho-=1/N; phi=spsolve(Lap,rho); G=phi-phi.mean()
d=(pos-pos[0]+S//2)%S-S//2; r=np.sqrt((d**2).sum(1)); sel=(r>6)&(r<S*0.25)
X=np.vstack([1/r[sel],np.ones(sel.sum())]).T; A,Bc=np.linalg.lstsq(X,G[sel],rcond=None)[0]; kappa=4*np.pi*A
# --- Landau critical velocity: min omega/|k| over the zone (U=K=1, c=4)
ns2={}; exec(open('flips.py').read().split('res={}')[0],ns2); Mk=ns2['Mk']
rng=np.random.default_rng(0); vmin=1e9; kmin=None
for _ in range(4000):
    kk=rng.uniform(-np.pi,np.pi,3)*0.5   # covers the zone (lattice units a/4)
    w2=np.sort(np.linalg.eigvalsh(Mk(kk)).real)[2:]; kn=np.linalg.norm(kk)
    if kn<1e-6: continue
    v=np.sqrt(max(w2.min(),0))/kn
    if v<vmin: vmin=v; kmin=kk
out=dict(target_alpha_inv_sea=target,alphaY_inv=aYinv,alpha2_inv=a2inv,H64=H64,H64_dev=H64/target-1,
 L1='PASS' if abs(H64/target-1)<=0.01 else 'FAIL',K_over_U_needed=(target/(4*np.pi))**2,
 kappa_L16=kappa,kappa_exact=4.0,v_c_over_c=vmin/4.0,k_at_min=[float(x) for x in kmin],S1='PASS' if vmin>0 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('lube.json','w'),indent=1)
