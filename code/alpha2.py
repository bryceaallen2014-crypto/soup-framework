"""v261 (see alpha2_predeclared.md): alpha from the derived triangle action, a natural link coupling, and the smoothing window.
S(delta, W, eps) is tri4.py's exact 1D form with eps as an argument (tri4.py runs on import, so the function is copied verbatim)."""
import mpmath as mp, numpy as np, json
from scipy.optimize import brentq
mp.mp.dps=40
def J1(x): return mp.besselk(1,x)/x
def J2(x): return mp.besselk(1,x)/x+3*mp.besselk(2,x)/x**2
def mk(poly): return lambda xi: mp.e**(-xi)*sum(mp.mpf(c)*xi**k for k,c in enumerate(poly))
Pstar=mk(['1','-1.8','0.7',mp.mpf(-1)/15])
def S(delta,W,eps):
    delta=mp.mpf(delta); eps=mp.mpf(eps); pref=mp.pi/5760*4*mp.pi
    xi=lambda t: eps*mp.pi*t**4/24
    tmax=(24*mp.mpf(200)/(mp.pi*eps))**mp.mpf(0.25)
    fE=lambda t: t**11*W(xi(t))*(J2(delta*t)-(J2(delta*t)-J1(delta*t))/3)
    fB=lambda t: t**11*W(xi(t))*(J2(delta*t)-J1(delta*t))
    pts=[0]+[tmax*k/12 for k in range(1,13)]
    return pref*mp.quad(fE,pts), pref*mp.mpf(2)/3*mp.quad(fB,pts)
out={}
# A0
A0={}
for e in ('0.05','0.1','0.2'):
    se,sb=S('1e-5',Pstar,e); pred=(mp.mpf('0.1')/mp.mpf(e))**3*10/mp.pi
    A0[e]=dict(SE=float(se),SB=float(sb),pred=float(pred),rel=float(abs(sb/pred-1))); print("A0",e,A0[e],flush=True)
out["A0"]=A0
# Standard Model one-loop running of 1/alpha_em above M_Z (hypercharge + SU(2)); below M_Z not needed (l_k << 1/M_Z)
MZ=91.1876; ia=127.95; s2=0.2312; iY0=ia*(1-s2); i20=ia*s2
def inv_alpha(E_GeV):
    L=np.log(E_GeV/MZ); return (iY0-41/6/(2*np.pi)*L)+(i20+19/6/(2*np.pi)*L)
hbarc=1.97327e-16; grain=3.39e-35
def lk_for_beta(beta):
    # alpha(l_k) = 12.5 eps^3 / beta, eps = (grain/l_k)^4  ->  solve 12.5 (grain/l)^12 / beta = 1/inv_alpha(hbarc/l)
    f=lambda ll: np.log(12.5*(grain/10**ll)**12/beta)+np.log(inv_alpha(hbarc/10**ll))
    ll=brentq(f,-36,-10); return 10**ll
betas={"1/(4pi)":1/(4*np.pi),"1/(2pi)":1/(2*np.pi),"1":1.0,"1.0111 (Wilson critical)":1.0111,"2pi":2*np.pi,"4pi":4*np.pi}
A1={}
for k,b in betas.items():
    l=lk_for_beta(b); A1[k]=dict(l_k_m=l,grains=l/grain,inv_alpha_there=float(inv_alpha(hbarc/l)),eps=(grain/l)**4)
    print("A1",k,A1[k])
inside=[k for k,v in A1.items() if 1e-31<=v["l_k_m"]<=1e-19]
out["A1"]=dict(results=A1,inside=inside,grade="PASS" if inside else "FAIL")
A2={}
for l in (1e-31,1e-19):
    eps=(grain/l)**4; ia_=inv_alpha(hbarc/l); A2[f"{l:g}"]=dict(inv_alpha=float(ia_),beta_needed=12.5*eps**3*ia_,g2_needed=1/(12.5*eps**3*ia_))
    print("A2",l,A2[f"{l:g}"])
out["A2"]=A2
# A3 (not graded): v244 noise/signal = 1.80 eps^2.58 T^3.63, times N^-gamma, gamma = 0.470 (v260, scalar), T = lambda, N = lambda^4 (grain units)
gam=0.470; lam=1.0/grain; N=lam**4
eps_max=(1/(1.80*lam**3.63*N**(-gam)))**(1/2.58)
out["A3"]=dict(eps_max=eps_max,l_k_min_m=eps_max**(-0.25)*grain,l_k_min_grains=eps_max**(-0.25),note="gauge-field noise, 1 m waves, gamma assumed from v260")
print("A3",out["A3"])
json.dump(out,open("alpha2.json","w"),indent=1)
