import json, numpy as np, cosmo, sys
from scipy.integrate import solve_ivp
L=cosmo.Model('lcdm',json.load(open('fits.json'))['bao+cmb+sn']['lcdm']['x'])
def bgL(a): Ob=(L.ob+0.000645)/L.h**2; return float(L.Ei(1/a-1)),(L.oc/L.h**2)/a**3,Ob/a**3
def grow(bg):
    def rhs(x,s):
        dc,db,y=s; a=np.exp(x); E,rc,rb=bg(a); return [-y/E,-y/E,(-2*E*y-1.5*(rc*dc+rb*db))/E]
    a0=1/199.; E0=bg(a0)[0]
    return solve_ivp(rhs,[np.log(a0),0],[a0,a0,-E0*a0],rtol=1e-8,atol=1e-13,dense_output=True)
def stats(bg,name,ref=None):
    s=grow(bg)
    def dm(a): E,rc,rb=bg(a); d=s.sol(np.log(a)); return (rc*d[0]+rb*d[1])/(rc+rb)
    return s,dm
def run(M,label):
    def bg(a):
        if M is None: return bgL(a)
        Y=M.s.sol(np.log(a)); u=Y[2]; return np.sqrt(M.Or/a**4+(M.Ob_+u)/a**3+M.R*max(Y[0],0)),u/a**3,M.Ob_/a**3
    s,dm=stats(bg,label); E,rc,rb=bg(1.0); return dm,rc+rb
import flagship
x=json.load(open(sys.argv[1]))['x'] if len(sys.argv)>1 else None
M=flagship.Flag(x)
dL,OmL=run(None,'lcdm'); dF,OmF=run(M,'flag')
# normalize to same early amplitude: both start at a0 with delta=a0
s8L=0.811; s8F=s8L*dF(1.0)/dL(1.0)
print('Omega_m today: LCDM %.3f  flagship %.3f'%(OmL,OmF))
print('sigma8: LCDM %.3f  flagship %.3f ; S8: LCDM %.3f flagship %.3f'%(s8L,s8F,s8L*np.sqrt(OmL/0.3),s8F*np.sqrt(OmF/0.3)))
for z in [0.3,0.5,0.7,1.0,1.5]:
    a=1/(1+z); h=1e-4
    f=lambda dm: (np.log(dm(a*np.exp(h)))-np.log(dm(a*np.exp(-h))))/(2*h)
    vL=s8L*dL(a)/dL(1)*f(dL); vF=s8F*dF(a)/dF(1)*f(dF); print(' fs8 z=%.1f LCDM %.3f flag %.3f ratio %.3f'%(z,vL,vF,vF/vL))
