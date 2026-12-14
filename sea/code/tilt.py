"""SEA-T8 tilt (pre-registered in sea/tilt_predeclared.md)."""
import numpy as np, math
rng=np.random.default_rng(3); N=100000
def draw(c,lo,hi):
    z=rng.standard_normal(N); return np.where(z<0,c+z*lo,c+z*hi)
def tilt(a,b,c):
    s=np.sqrt(np.stack([a,b,c])); n=np.sqrt((s*s).sum(0)); par=s.sum(0)/math.sqrt(3)
    return np.degrees(np.arccos(par/n))-45
S1=dict(u=(2.16,.26,.49),d=(4.70,.17,.48),s=(93.5,.8,.8),c=(1273,4.6,4.6),b=(4183,7,7),t=(172570,290,290))
S2c=dict(u=1.27,d=2.90,s=55,c=619,b=2860,t=171700)
S2={k:(S2c[k],S1[k][1]/S1[k][0]*S2c[k],S1[k][2]/S1[k][0]*S2c[k]) for k in S1}
widths=[]
for name,S in (("S1 quoted",S1),("S2 at 91 GeV",S2)):
    m={k:np.clip(draw(*v),1e-6,None) for k,v in S.items()}
    du=tilt(m['u'],m['c'],m['t']); dd=tilt(m['d'],m['s'],m['b']); r=du/dd
    lo,med,hi=np.percentile(r,[2.5,50,97.5]); widths.append(hi/lo)
    passes={R:(lo<=v<=hi) for R,v in (("R1 |Q| ->2",2),("R2 Q^2 ->4",4),("R3 colour ->1",1))}
    print(f"{name}: D_up {np.median(du):.2f} D_down {np.median(dd):.2f} deg; ratio median {med:.2f}, 95% [{lo:.2f}, {hi:.2f}]  ",passes)
# chance: log-uniform target in [0.5,8], interval of the same relative width (use the wider of the two)
W=max(widths); t=np.exp(rng.uniform(math.log(.5),math.log(8),200000))
lo_t=t/math.sqrt(W); hi_t=t*math.sqrt(W)
hit=np.zeros_like(t,bool)
for v in (1,2,4): hit|=(lo_t<=v)&(v<=hi_t)
print(f"interval relative width x{W:.2f}; P_chance = {hit.mean():.3f}")
