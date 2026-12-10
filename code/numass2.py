"""v266 (see numass2_predeclared.md): v200 sign-flip Koide neutrino masses with JUNO 2026 splittings."""
import numpy as np, json
from scipy.optimize import brentq
def solve(d21,d31):
    def Q(m1):
        m2=np.sqrt(m1**2+d21); m3=np.sqrt(m1**2+d31)
        return (m1+m2+m3)/(-np.sqrt(m1)+np.sqrt(m2)+np.sqrt(m3))**2-2/3
    ms=np.logspace(-8,-1,4000); v=[Q(m) for m in ms]
    roots=[brentq(Q,ms[i],ms[i+1]) for i in range(len(ms)-1) if np.sign(v[i])!=np.sign(v[i+1])]
    out=[]
    for m1 in roots:
        m2=np.sqrt(m1**2+d21); m3=np.sqrt(m1**2+d31); out.append(dict(m1=m1,m2=m2,m3=m3,sum=m1+m2+m3))
    return out
d21,s21=7.388e-5,0.078e-5; d31,s31=2.509e-3,0.026e-3
base=solve(d21,d31); print("roots",base)
r=base[0]
sig=np.sqrt((solve(d21+s21,d31)[0]["sum"]-r["sum"])**2+(solve(d21,d31+s31)[0]["sum"]-r["sum"])**2)
floor=np.sqrt(d21)+np.sqrt(d31)
N1=dict(**r,sum_sigma=sig,NO_floor=floor,above_floor_meV=(r["sum"]-floor)*1e3)
grade="PASS" if r["sum"]<0.0592 else ("FAIL" if r["sum"]>0.0642 else "MARGINAL")
N2=dict(sum=r["sum"],bounds={"0.0592 (BAO+LyaFS+CMB)":r["sum"]<0.0592,"0.0565 (BAO no LyaFS + ground CMB)":r["sum"]<0.0565,
        "0.0642 (BAO+Planck+ACT)":r["sum"]<0.0642,"0.0654 (+DES-Dovekie)":r["sum"]<0.0654},grade=grade,
        floor_vs_0592=floor<0.0592,floor_vs_0565=floor<0.0565)
# N4: m_bb range for NO with PMNS (JUNO s12; NuFIT 6.0 s13), Majorana phases free
s12=0.3036; s13=0.02215; c12=1-s12; c13=1-s13
a=np.array([c12*c13*r["m1"], s12*c13*r["m2"], s13*r["m3"]])
mbb_max=a.sum(); mbb_min=max(0,2*a.max()-a.sum())
mbeta=np.sqrt(c12*c13*r["m1"]**2+s12*c13*r["m2"]**2+s13*r["m3"]**2)
N4=dict(sum_minus_floor_meV=(r["sum"]-floor)*1e3,best_future_sigma_sum_eV=[0.01,0.02],separable=False,
        mbb_range_meV=[mbb_min*1e3,mbb_max*1e3],next_gen_0nubb_meV=[10,20],mbeta_meV=mbeta*1e3)
out=dict(N1=N1,N2=N2,N3=dict(needs="NO",data="NO favoured: JUNO+accelerators >=2.1 sigma (BF 10.2); DESI IO excluded >3 sigma",grade="PASS"),N4=N4)
for k,v in out.items(): print(k,v)
json.dump(out,open("numass2.json","w"),indent=1,default=float)
