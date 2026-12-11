"""v281 (see gcpmix_predeclared.md)."""
import numpy as np, json
S=np.roll(np.eye(3),1,axis=1); P=np.array([[1,0,0],[0,0,1],[0,1,0]],float); r2=np.sqrt(2)
def circ(M,d): return M*np.eye(3)+M/r2*(np.exp(1j*d)*S+np.exp(-1j*d)*S.T)
de=0.2222220471; He=circ(1.0,de)
sf=json.load(open('signflip.json')); lam=np.array(sf['S2']['eigs']); dn=sf['S2']['delta_nu']; Hn=circ(lam.sum()/3,dn)
assert np.allclose(He.conj(),P@He@P) and np.allclose(Hn.conj(),P@Hn@P)
def eig_sorted(Hm,sq=True):
    w,V=np.linalg.eigh(Hm); key=w**2 if sq else w; o=np.argsort(key); return w[o],V[:,o]
we,Ue=eig_sorted(He)                       # columns e, mu, tau (ascending mass)
e0=np.array([1,0,0.]); ep=np.array([0,1,1])/r2; em=np.array([0,1,-1])/r2
def R(th,s): 
    B=np.column_stack([e0,ep,em]); Rot=np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,s]]); return B@Rot@B.T
def angles(U):
    a=np.abs(U)**2; s13=a[0,2]; s12=a[0,1]/(1-s13); s23=a[1,2]/(1-s13)
    J=np.imag(U[0,0]*U[1,1]*np.conj(U[0,1])*np.conj(U[1,0])); return s12,s13,s23,J
data=dict(s12=(0.3036,0.0064),s13=(0.02215,0.00057),s23=(0.470,0.017))
rows=[]; maxJ=0
for s in (1,-1):
    for th in np.linspace(0,np.pi,20001)[:-1]:
        Rm=R(th,s); Hn_r=Rm@Hn@Rm.T
        assert np.allclose(Hn_r.conj(),P@Hn_r@P)
        mnu=Hn_r@P@Hn_r.T                          # Majorana light matrix (v278 structure)
        w,V=np.linalg.eigh(mnu@mnu.conj().T); o=np.argsort(w); Vn=V[:,o]
        U=Ue.conj().T@Vn; s12,s13,s23,J=angles(U); maxJ=max(maxJ,abs(J))
        chi=[((s12-data['s12'][0])/data['s12'][1]),((s13-data['s13'][0])/data['s13'][1]),((s23-data['s23'][0])/data['s23'][1])]
        rows.append(dict(sign=s,theta=float(th),s12=float(s12),s13=float(s13),s23=float(s23),J=float(J),pulls=[float(c) for c in chi],chi2=float(sum(c*c for c in chi))))
best=min(rows,key=lambda r:r['chi2']); ok=[r for r in rows if all(abs(p)<3 for p in r['pulls'])]
out=dict(G1=dict(max_abs_J=float(maxJ),grade='PASS' if maxJ<1e-12 else 'FAIL'),G2=dict(best=best,n_within_3sigma=len(ok),grade='PASS' if ok else 'FAIL'),
         G3=dict(prediction_deg=[0,180],nufit_NO_best=212,pull_180=(212-180)/41,pull_0=(212-360)/26))
print(json.dumps(out,indent=1)); json.dump(out,open('gcpmix.json','w'),indent=1)
