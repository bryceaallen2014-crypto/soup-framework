import numpy as np, json
from scipy.optimize import brentq, minimize_scalar, fsolve
hc=197.327; ms=93.5
def xroot(mu):
    f=lambda x: np.tan(x)-x/(1-mu-np.sqrt(x*x+mu*mu))
    return brentq(f,np.pi/2+1e-6,np.pi-1e-9)
def omega(m,R): mu=m*R/hc; x=xroot(mu); return np.sqrt(x*x+mu*mu)*hc/R, x, mu
def mom(m,R):
    w,x,mu=omega(m,R); W=np.sqrt(x*x+mu*mu)
    return R/6*(4*W+2*mu-3)/(2*W*(W-1)+mu)
def E(quarks,S,B,C,R):
    rs=mom(ms,R)/mom(0,R)
    e=sum(omega(ms if q=='s' else 0,R)[0] for q in quarks)
    return e+4*np.pi/3*B*R**3/hc**3+C*hc/R*S(rs)
def M(quarks,S,B,C):
    return minimize_scalar(lambda R:E(quarks,S,B,C,R),bounds=(0.2,3),method='bounded').fun
H={ 'N':('uud',lambda r:-3),'Delta':('uuu',lambda r:3),
 'Lambda':('uds',lambda r:-3),'Sigma':('uds',lambda r:1-4*r),'Xi':('uss',lambda r:r*r-4*r),
 'Sigmastar':('uds',lambda r:1+2*r),'Xistar':('uss',lambda r:r*r+2*r),'Omega':('sss',lambda r:3*r*r),
 'rho':('ud',lambda r:2*1),'Kstar':('us',lambda r:2*r),'phi':('ss',lambda r:2*r*r),
 'pi':('ud',lambda r:-6),'K':('us',lambda r:-6*r)}
pdg=dict(N=938.9185,Delta=1232.0,Lambda=1115.683,Sigma=1193.154,Xi=1318.285,Sigmastar=1384.58,Xistar=1533.4,Omega=1672.45,
 rho=778.96,Kstar=893.61,phi=1019.461,pi=138.04,K=495.64)
def res(p):
    B,C=p[0]**4,p[1]
    return [M(H['N'][0],H['N'][1],B,C)-pdg['N'], M(H['Delta'][0],H['Delta'][1],B,C)-pdg['Delta']]
b4,C=fsolve(res,[145,0.05])
B=b4**4
pred={k:M(q,S,B,C) for k,(q,S) in H.items()}
dev={k:round(100*(pred[k]-pdg[k])/pdg[k],1) for k in pred}
H1=all(abs(dev[k])<5 for k in ['Lambda','Sigma','Xi','Sigmastar','Xistar','Omega'])
H2=all(abs(dev[k])<10 for k in ['rho','Kstar','phi'])
H3=1/1.5<=b4/58.0<=1.5
Rn=minimize_scalar(lambda R:E('uud',H['N'][1],B,C,R),bounds=(0.2,3),method='bounded').x
out=dict(B_quarter_MeV=b4,C=C,R_nucleon_fm=Rn,pred={k:round(v,1) for k,v in pred.items()},dev_percent=dev,
 H1='PASS' if H1 else 'FAIL',H2='PASS' if H2 else 'FAIL',H3='PASS' if H3 else 'FAIL',B_sea_quarter=58.0,ratio=b4/58.0)
print(json.dumps(out,indent=1)); json.dump(out,open('bag.json','w'),indent=1)
