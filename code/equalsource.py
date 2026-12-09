"""v174: stress (gravity source) of a bound breather and a moving knot on the soup chain."""
import numpy as np, json
K=81.84; U=1.0; I=1.0; dt=0.01; w=np.sqrt(K/U); c=np.sqrt(K/I)
def run(theta,vel,N,twist,T):
    def force(th):
        d=np.diff(np.concatenate([th,[th[0]+twist]]))    # link i: th[i+1]-th[i] (periodic, twisted)
        s=K*np.sin(d); return (s-np.roll(s,1))-U*np.sin(th)
    def parts(th,v):
        d=np.diff(np.concatenate([th,[th[0]+twist]]))
        ek=0.5*I*v**2; eg=K*(1-np.cos(d)); ep=U*(1-np.cos(th)); return ek,eg,ep
    th=theta.copy(); v=vel.copy(); f=force(th); Ps=[];Es=[];slopes=[]
    for n in range(int(T/dt)):
        v+=0.5*dt*f; th+=dt*v; f=force(th); v+=0.5*dt*f
        if n%10==0:
            ek,eg,ep=parts(th,v); Ps.append(ek.sum()+eg.sum()-ep.sum()); Es.append(ek.sum()+eg.sum()+ep.sum())
            slopes.append(np.max(np.diff(np.concatenate([th,[th[0]+twist]]))))
    return np.array(Ps),np.array(Es),np.array(slopes)
N=600; x=np.arange(N)-N/2
# B1 breather
Om=0.5; q=np.sqrt(1-Om**2)
P,E,_=run(np.zeros(N),4*q/np.cosh(q*x/w),N,0.0,20*2*np.pi/Om)
B1=dict(P_over_E=float(P.mean()/E.mean()),E=float(E.mean()),E_drift=float((E[-1]-E[0])/E[0]),binding_fraction=float(1-np.sqrt(1-Om**2)))
B1['pass']=abs(B1['P_over_E'])<0.01
# rest knot slope for width reference
P0,E0,s0=run(4*np.arctan(np.exp(x/w)),np.zeros(N),N,2*np.pi,50)
vv=0.5*c; g=1/np.sqrt(1-0.25)
th=4*np.arctan(np.exp(g*x/w)); slope=(2*g/w)/np.cosh(g*x/w)
P1,E1,s1=run(th,-vv*slope,N,2*np.pi,300)
M=dict(P_over_E=float(P1.mean()/E1.mean()),width_ratio=float(s0.mean()/s1.mean()),rest_P_over_E=float(P0.mean()/E0.mean()),E_drift=float((E1[-1]-E1[0])/E1[0]))
M['M1_pass']=abs(M['P_over_E']-0.25)<=0.01; M['M2_pass']=abs(M['width_ratio']/0.8660-1)<=0.02
out=dict(B1=B1,moving=M,PASS=bool(B1['pass'] and M['M1_pass'] and M['M2_pass']))
print(json.dumps(out,indent=1)); json.dump(out,open('equalsource.json','w'),indent=1)
