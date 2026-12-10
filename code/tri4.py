"""v241b (see tri4_predeclared.md): exact 1D form of the averaged triangle action, mpmath 40 digits."""
import mpmath as mp, json, numpy as np
mp.mp.dps=40
eps=mp.mpf('0.1')
def J1(x): return mp.besselk(1,x)/x
def J2(x): return mp.besselk(1,x)/x+3*mp.besselk(2,x)/x**2
def mk(poly):
    return lambda xi: mp.e**(-xi)*sum(mp.mpf(c)*xi**k for k,c in enumerate(poly))
def S(delta,W):
    delta=mp.mpf(delta); pref=mp.pi/5760*4*mp.pi
    xi=lambda t: eps*mp.pi*t**4/24
    tmax=(24*mp.mpf(200)/(mp.pi*eps))**mp.mpf(0.25)
    fE=lambda t: t**11*W(xi(t))*(J2(delta*t)-(J2(delta*t)-J1(delta*t))/3)
    fB=lambda t: t**11*W(xi(t))*(J2(delta*t)-J1(delta*t))
    pts=[0]+[tmax*k/12 for k in range(1,13)]
    return pref*mp.quad(fE,pts), pref*mp.mpf(2)/3*mp.quad(fB,pts)
Pstar=mk(['1','-1.8','0.7',mp.mpf(-1)/15]); BD=mk(['1','-9','8',mp.mpf(-4)/3])
out={}
import tri2
H0={}
for k in (0,2):
    Wm=mk(['0']*k+['1']); Wn=lambda xi,k=k: np.exp(-xi)*xi**k
    for d in (0.04,0.02):
        se,sb=S(d,Wm); ge,gb=tri2.run(d,Wn)
        H0[f"{k}_{d}"]=dict(oneD=[float(se),float(sb)],grid=[ge,gb],rel=[float(abs(se/ge-1)),float(abs(sb/gb-1))])
        print("H0",k,d,float(se),ge,float(sb),gb,flush=True)
out["H0"]=H0
P={}
for d in ('1e-3','1e-4','1e-5','1e-6'):
    se,sb=S(d,Pstar); P[d]=[float(se),float(sb),float(se/sb)]; print("P*",d,P[d],flush=True)
out["Pstar"]=P
C={}
for d in ('1e-3','1e-4'):
    se,sb=S(d,BD); C[d]=[float(se),float(sb)]; print("BD",d,C[d],flush=True)
out["BD_control"]=C
g=dict(H0=all(max(v["rel"])<0.005 for v in H0.values()),
       H1=abs(P['1e-4'][0]/P['1e-3'][0]-1)<0.01 and abs(P['1e-4'][1]/P['1e-3'][1]-1)<0.01,
       H2=abs(P['1e-4'][2]+1)<0.01,
       H3=all(abs(P[a][1]/P['1e-6'][1]-1)<0.001 for a in ('1e-4','1e-5')),
       H4=abs(C['1e-4'][0]/C['1e-3'][0])>10)
out["grades"]={k:bool(v) for k,v in g.items()}
json.dump(out,open("tri4.json","w"),indent=1); print(out["grades"])
