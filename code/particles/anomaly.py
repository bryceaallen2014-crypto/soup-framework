import numpy as np, json
from fractions import Fraction as F
def wall(q,N=None,d=0.5):
    N=N or 300*q; n=np.arange(N-1); th=np.where(n<N//2,0,2*np.pi*(q-1)/q)
    t=1+d*np.cos(2*np.pi*n/q+th); H=np.diag(-t,1); H=H+H.T
    e,v=np.linalg.eigh(H); k=N//q
    # mu in the lowest gap (largest spacing near 1/q filling)
    lo,hi=int(0.8*k),int(1.2*k); j=lo+np.argmax(np.diff(e[lo:hi])); mu=.5*(e[j]+e[j+1])
    rho=(v[:,e<mu]**2).sum(1)-1/q; x=np.arange(N)
    w=0.5*(1-np.tanh((abs(x-N//2)-40*q)/q)); return float((w*rho).sum())
A1={q:wall(q) for q in (2,3,4,5)}
A1ok={q:min(abs(Q%1-F(1,q)),abs(Q%1-(1-F(1,q))))<0.02 for q,Q in A1.items()}
def anomalies(q):
    N=q; Qd=F(-1,q); Qu=Qd+1
    YQ=Qu-F(1,2); Yu=Qu; Yd=Qd; YL=F(-1,2); Ye=F(-1)
    return dict(SU3sqY=2*YQ-Yu-Yd, SU2sqY=N*YQ+YL, gravY=2*N*YQ-N*Yu-N*Yd+2*YL-Ye,
                Y3=2*N*YQ**3-N*Yu**3-N*Yd**3+2*YL**3-Ye**3, Witten_doublets=N+1)
A2={}
for q in (2,3,4,5):
    a=anomalies(q); ok=all(v==0 for k,v in a.items() if k!='Witten_doublets') and a['Witten_doublets']%2==0
    A2[q]=dict({k:str(v) for k,v in a.items()},all_cancel=ok)
A2pass=A2[3]['all_cancel'] and not any(A2[q]['all_cancel'] for q in (2,4,5))
out=dict(A1_wall_charges=A1,A1='PASS' if all(A1ok.values()) else 'FAIL',A1_detail=A1ok,A2=A2,A2_verdict='PASS' if A2pass else 'FAIL')
print(json.dumps(out,indent=1,default=str)); json.dump(out,open('anomaly.json','w'),indent=1,default=str)
