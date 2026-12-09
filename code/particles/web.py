import numpy as np, json, itertools
def fritzsch(m1,m2,m3):
    C=m1-m2+m3; A2=m1*m2*m3/C; B2=m1*m2-m1*m3+m2*m3-A2
    M=np.array([[0,np.sqrt(A2),0],[np.sqrt(A2),0,np.sqrt(B2)],[0,np.sqrt(B2),C]])
    e,O=np.linalg.eigh(M); idx=np.argsort(abs(e)); return O[:,idx], e[idx]
Ou,eu=fritzsch(1.38e-3,0.638,172.1); Od,ed=fritzsch(2.82e-3,0.057,2.86)
meas=dict(us=0.2245,cb=0.0410,ub=0.00382,J=3.08e-5)
def V(a,b,su=(1,1,1),sd=(1,1,1)):
    P=np.diag([1,np.exp(1j*a),np.exp(1j*b)]); return (Ou*np.array(su)).T@P@(Od*np.array(sd))
def obs(Vm):
    J=np.imag(Vm[0,1]*Vm[1,2]*np.conj(Vm[0,2])*np.conj(Vm[1,1]))
    return dict(us=abs(Vm[0,1]),cb=abs(Vm[1,2]),ub=abs(Vm[0,2]),J=abs(J))
# W1: real, all relative sign choices (phases 0 or pi)
w1=[]
for a,b in itertools.product((0,np.pi),repeat=2):
    o=obs(V(a,b)); dev={k:o[k]/meas[k]-1 for k in ('us','cb','ub')}; w1.append(dict(a=a,b=b,**{k:round(float(v),5) for k,v in o.items()},maxdev=max(abs(x) for x in dev.values())))
W1=min(x['maxdev'] for x in w1)<=0.20
# W2: scan
best=None
for a in np.linspace(0,2*np.pi,361):
    for b in np.linspace(0,2*np.pi,361):
        o=obs(V(a,b)); d=max(abs(o[k]/meas[k]-1) for k in ('us','cb','ub')); dj=abs(o['J']/meas['J']-1)
        s=max(d,dj/3)
        if best is None or s<best[0]: best=(s,a,b,o,d,dj)
W2=best[4]<=0.10 and best[5]<=0.30
# minimum achievable |V_cb| over all phases (diagnostic)
mincb=min(obs(V(a,b))['cb'] for a in np.linspace(0,2*np.pi,181) for b in np.linspace(0,2*np.pi,181))
out=dict(W1_choices=w1,W1='PASS' if W1 else 'FAIL',W2_best=dict(a=best[1],b=best[2],**{k:float(v) for k,v in best[3].items()},mag_maxdev=best[4],J_dev=best[5]),
 W2='PASS' if W2 else 'FAIL',min_Vcb_any_phase=mincb)
print(json.dumps(out,indent=1)); json.dump(out,open('web.json','w'),indent=1)
