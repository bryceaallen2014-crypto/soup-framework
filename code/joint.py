"""v282 (see joint_predeclared.md)."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Rot
S=np.roll(np.eye(3),1,axis=1); P=np.array([[1,0,0],[0,0,1],[0,1,0]],float); r2=np.sqrt(2)
def circ(M,d): return M*np.eye(3)+M/r2*(np.exp(1j*d)*S+np.exp(-1j*d)*S.T)
He=circ(1.0,0.2222220471); we,Ve=np.linalg.eigh(He); Ue=Ve[:,np.argsort(we**2)]
sf=json.load(open('signflip.json')); lam=np.array(sf['S2']['eigs']); H=circ(lam.sum()/3,sf['S2']['delta_nu'])
L=1.2e19; v=174.1
def takagi(Ms):
    A=np.block([[Ms.real,Ms.imag],[Ms.imag,-Ms.real]]); w,V=np.linalg.eigh(A); idx=np.argsort(w)[::-1][:3]
    W=V[:3,idx]-1j*V[3:,idx]; W,_=np.linalg.qr(W); D=W.conj().T@Ms@W.conj(); W=W@np.diag(np.exp(1j*np.angle(np.diag(D))/2))
    return np.abs(np.diag(W.conj().T@Ms@W.conj())),W
data=dict(r=(0.02945,0.00044),s12=(0.3036,0.0064),s13=(0.02215,0.00057),s23=(0.470,0.017))
def model(p):
    a1,a2,a3,ly=p; y=np.exp(ly); R=Rot.from_euler('zyz',[a1,a2,a3]).as_matrix()
    Y=y*H/np.abs(lam).max(); M=y**2*6.1e14; A=Y.conj().T@Y; c=2*np.log(L/M)/(16*np.pi**2)
    MR0=M*R@P@R.T; MR=MR0-c*(A.T@MR0+MR0@A)
    mnu=Y@np.linalg.inv(MR)@Y.T*v**2
    m,Wn=takagi(mnu); o=np.argsort(m); m=m[o]; Un=Wn[:,o]
    U=Ue.conj().T@Un; a=np.abs(U)**2; s13=a[0,2]; s12=a[0,1]/(1-s13); s23=a[1,2]/(1-s13)
    J=np.imag(U[0,0]*U[1,1]*np.conj(U[0,1])*np.conj(U[1,0]))
    r=(m[1]**2-m[0]**2)/(m[2]**2-m[0]**2)
    Ms,W=takagi(MR); Yp=Y@W.conj(); h=Yp.conj().T@Yp; G=np.real(np.diag(h))*Ms/(8*np.pi); eps=np.zeros(3)
    for i in range(3):
        for j in range(3):
            if i==j: continue
            dm=Ms[i]**2-Ms[j]**2; eps[i]+=np.imag(h[i,j]**2)/np.real(h[i,i]*h[j,j])*dm*Ms[i]*G[j]/(dm**2+Ms[i]**2*G[j]**2)
    mt=np.real(np.diag(h))*v**2/Ms*1e9; kap=0.3/(mt/1.08e-3)**1.16; eta=abs(0.0096*np.sum(eps*kap))+1e-300
    c12,c13,c23=np.sqrt(1-s12),np.sqrt(1-s13),np.sqrt(1-s23); den=np.sqrt(s12*s13*s23)*c12*c13**2*c23
    sind=float(np.clip(J/den,-1,1)) if den>0 else 0.0
    Q=(m**2).sum()  # placeholder not used
    return dict(r=r,s12=s12,s13=s13,s23=s23,eta=eta,J=J,sin_delta=sind,y=y)
def chi2(p):
    try: o=model(p)
    except Exception: return 1e9
    c=sum(((o[k]-data[k][0])/data[k][1])**2 for k in data)+(np.log(o['eta']/6.1e-10)/np.log(3))**2
    return c if np.isfinite(c) else 1e9
rng=np.random.default_rng(282); best=None; pts=[]
for t in range(250):
    x0=[rng.uniform(0,2*np.pi),rng.uniform(0,np.pi),rng.uniform(0,2*np.pi),np.log(rng.uniform(0.05,1.0))]
    r=minimize(chi2,x0,method='Nelder-Mead',options={'xatol':1e-7,'fatol':1e-7,'maxiter':4000})
    pts.append((r.fun,r.x))
    if best is None or r.fun<best.fun: best=r
o=model(best.x)
pulls={k:float((o[k]-data[k][0])/data[k][1]) for k in data}; pulls['eta(log)']=float(np.log(o['eta']/6.1e-10)/np.log(3))
near=[model(x) for f,x in pts if f<best.fun+4]
out=dict(best_chi2=float(best.fun),best_params=best.x.tolist(),pulls=pulls,y=float(o['y']),eta=float(o['eta']),sin_delta=o['sin_delta'],
         K1='PASS' if all(abs(v)<3 for v in pulls.values()) else 'FAIL',
         sin_delta_range_near=[float(min(n['sin_delta'] for n in near)),float(max(n['sin_delta'] for n in near))] if near else None,
         n_near=len(near))
print(json.dumps(out,indent=1)); json.dump(out,open('joint.json','w'),indent=1)
