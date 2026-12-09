# Quick check (not a pre-registered test): does a lepton-like point contraction change the 'pressure' (area / dilatation)
# of the sheet around it, or only shear it? Elasticity (Eshelby) says: outside a centre of dilatation, area change ~ 0.
import numpy as np, json
src=open('crackA.py').read().split('def run(mode)')[0]
src=src.replace("return stretch","return U")
ns={}; exec(src,ns); P,B,N,driven,r=ns['P'],ns['B'],ns['N'],ns['driven'],ns['r']
phi=np.arctan2(P[:,1],P[:,0]); rh=P/np.maximum(r,1e-9)[:,None]
def area_change(mode,a=0.02):
    prof=(-a*np.ones(N)) if mode=='lep' else a*np.cos(3*phi)
    U=np.zeros((N,2)); U[driven]=prof[driven,None]*rh[driven]
    U=ns['solve'](np.ones(len(B),bool),U.ravel())
    # triangles from lattice: use bonds to build up-triangles via index arithmetic
    L=ns['L']; idx=ns['idx']; out=[]
    for j in range(L-1):
        for i in range(L-1):
            a_,b_,c_=idx[(i,j)],idx[(i+1,j)],idx[(i,j+1)]
            X=P[[a_,b_,c_]]; Y=X+U[[a_,b_,c_]]
            cr=lambda p,q:p[0]*q[1]-p[1]*q[0]; A0=cr(X[1]-X[0],X[2]-X[0])/2; A1=cr(Y[1]-Y[0],Y[2]-Y[0])/2
            out.append((np.hypot(*X.mean(0)),A1/A0-1))
    out=np.array(out); ring=(out[:,0]>5)&(out[:,0]<12); core=out[:,0]<3
    return dict(core_area_change=float(out[core,1].mean()),outside_area_change_mean=float(out[ring,1].mean()),
                outside_area_change_rms=float(np.sqrt((out[ring,1]**2).mean())))
import warnings; warnings.filterwarnings('ignore')
res={m:area_change(m) for m in ('lep','qrk')}; print(json.dumps(res,indent=1)); json.dump(res,open('dilation_check.json','w'),indent=1)
