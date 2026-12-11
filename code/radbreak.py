"""v280 (see radbreak_predeclared.md)."""
import numpy as np, json
sf=json.load(open('signflip.json')); lam=np.array(sf['S2']['eigs']); Mc=lam.sum()/3; d=sf['S2']['delta_nu']
S=np.roll(np.eye(3),1,axis=1); P=np.array([[1,0,0],[0,0,1],[0,1,0]],float)
H=Mc*np.eye(3)+Mc/np.sqrt(2)*(np.exp(1j*d)*S+np.exp(-1j*d)*S.T)
L=1.2e19; v=174.1
def takagi(Msym):
    # Takagi: Msym = W diag(s) W^T, W unitary (via eigen-decomposition of the 6x6 real form)
    A=np.block([[Msym.real,Msym.imag],[Msym.imag,-Msym.real]])
    w,V=np.linalg.eigh(A); idx=np.argsort(w)[::-1][:3]
    s=w[idx]; X=V[:3,idx]; Yv=V[3:,idx]; W=X-1j*Yv
    W,_=np.linalg.qr(W)                       # orthonormalise
    D=W.conj().T@Msym@W.conj(); ph=np.exp(1j*np.angle(np.diag(D))/2); W=W@np.diag(ph)
    return np.abs(np.diag(W.conj().T@Msym@W.conj())),W
def run(y):
    M=y**2*6.1e14; Y=y*H/np.abs(lam).max(); A=Y.conj().T@Y
    c=2*np.log(L/M)/(16*np.pi**2)
    MR=M*P-c*(A.T@(M*P)+(M*P)@A)
    brk=MR/M-P; brk_sym=(brk+P@brk@P)/2; brk_real=np.real(brk_sym)    # P-commuting real part = CP-safe
    breaking=float(np.linalg.norm(brk-brk_real)/np.linalg.norm(P))
    Ms,W=takagi(MR); Yp=Y@W.conj(); h=Yp.conj().T@Yp
    G=np.real(np.diag(h))*Ms/(8*np.pi); eps=np.zeros(3); cp=0.0
    for i in range(3):
        for j in range(3):
            if i==j: continue
            im=np.imag(h[i,j]**2); cp=max(cp,abs(im)/np.real(h[i,i]*h[j,j])); dm=Ms[i]**2-Ms[j]**2
            eps[i]+=im/np.real(h[i,i]*h[j,j])*dm*Ms[i]*G[j]/(dm**2+Ms[i]**2*G[j]**2)
    mt=np.real(np.diag(h))*v**2/Ms*1e9; kap=0.3/(mt/1.08e-3)**1.16
    eta=float(abs(0.0096*np.sum(eps*kap)))
    mnu=Y@np.linalg.inv(MR)@Y.T*v**2*1e9; ml=np.sort(np.linalg.svd(mnu,compute_uv=False))
    # Koide with signs from v278 structure: compare light masses with lambda^2 pattern via relative shifts
    target=np.sort(lam**2); target=target/target.max(); shift=float(np.max(np.abs(ml/ml.max()-target)/target))
    return dict(y=y,M_GeV=M,breaking=breaking,cp_max=float(cp),eta_B=eta,light_mass_rel_shift=shift,split_rel=float((Ms.max()-Ms.min())/Ms.mean()))
ys=[0.05,0.07,0.1,0.15,0.2,0.3,0.4,0.5,0.7,1.0]
rows=[run(y) for y in ys]
for r in rows: print({k:(f"{v:.3g}" if isinstance(v,float) else v) for k,v in r.items()})
reach=[r for r in rows if r['eta_B']>=6.1e-10 and r['y']>=0.1]
out=dict(rows=rows,R1='PASS' if any(r['breaking']>=6e-3 and r['y']<=1 for r in rows) else 'FAIL',
         R2='PASS' if max(r['cp_max'] for r in rows)>1e-6 else 'FAIL',
         R3='PASS' if reach else 'FAIL',y_reaching=[r['y'] for r in reach])
print({k:v for k,v in out.items() if k!='rows'}); json.dump(out,open('radbreak.json','w'),indent=1)
