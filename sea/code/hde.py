"""SEA-T3 hde (pre-registered in sea/hde_predeclared.md). Li holographic dark energy, c = 1, vs DESI DR2 w0waCDM (arXiv:2503.14738 eqs 26-28)."""
import math
def pred(Om,c=1.0):
    s=math.sqrt(Om); w0=-1/3-2*s/(3*c); wa=(1/(3*c*s))*Om*(1-Om)*(1+2*s/c); return w0,wa
# (mean w0, sig w0, mean wa, sig_wa_minus, sig_wa_plus)
D={"Pantheon+":(-0.838,0.055,-0.62,0.19,0.22),"Union3":(-0.667,0.088,-1.09,0.27,0.31),"DESY5":(-0.752,0.057,-0.86,0.20,0.23)}
def chi2(w0,wa,d,r):
    m0,s0,ma,sm,sp=d; sa=sp if wa>ma else sm   # side of the asymmetric error toward the point
    x,y=(w0-m0)/s0,(wa-ma)/sa; return (x*x-2*r*x*y+y*y)/(1-r*r)
for Om in (0.685,0.68,0.70):
    w0,wa=pred(Om); print(f"Omega_de={Om}: c=1 prediction w0={w0:.3f}, wa={wa:+.3f}")
w0,wa=pred(0.685); verdicts=[]
for r in (-0.8,-0.9,-0.95):
    row=[]
    for k,d in D.items():
        x=chi2(w0,wa,d,r); L=chi2(-1,0,d,r); row.append(x); print(f"  rho={r:+.2f} {k:9s}: HDE dchi2={x:6.1f}   LCDM dchi2={L:6.1f}")
    v="PASS" if all(x<6.18 for x in row) else "FAIL" if all(x>11.8 for x in row) else "MIXED"; verdicts.append(v); print("   ->",v)
print("verdicts:",verdicts)
# reported, not scored: best c
best=min(((sum(chi2(*pred(0.685,c),d,-0.9) for d in D.values()),c) for c in [i/100 for i in range(30,301)]))
print(f"best-fit c (rho=-0.9, summed): c={best[1]:.2f}, pred={tuple(round(v,3) for v in pred(0.685,best[1]))}, sum dchi2={best[0]:.1f}")
