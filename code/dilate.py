"""v140: inertial knot + causal KG wake + TIME DILATION of the knot's clock (ticks every 1 unit of proper time, lab interval gamma).
Field from a tick at lab time t_m read at tick lab time t_n: h = cos(2pi tau)/tau * exp(-(t_n-t_m)/Me), tau = sqrt(dt^2 - d^2/c^2),
tau floored at 0.5, zero outside light cone."""
import numpy as np
from inert import C2, TMIN
def dhdd(d,s,Me):
    tau2=s*s-d*d/C2; inside=tau2>0; tau=np.sqrt(np.clip(tau2,TMIN**2,None))
    out=(-2*np.pi*np.sin(2*np.pi*tau)/tau-np.cos(2*np.pi*tau)/tau**2)*(-d/(C2*tau))*np.exp(-s/Me)
    return np.where(inside,out,0.0)
def Ft_theory(R,w,Me):
    u=w*R
    if u*u>=C2: return np.nan
    g=1/np.sqrt(1-u*u/C2); j=np.arange(1,int(6*Me/g)+2.); s=j*g; ang=w*s; d=2*R*np.abs(np.sin(ang/2))+1e-12
    return -(dhdd(d,s,Me)*R*np.sin(ang)/d).sum()
def stable(w,Me,Rs,sign=-1):
    F=sign*np.array([Ft_theory(R,w,Me) for R in Rs]); out=[]
    for i in range(len(Rs)-1):
        if np.isfinite(F[i]) and np.isfinite(F[i+1]) and F[i]>0 and F[i+1]<=0: out.append(Rs[i]+(Rs[i+1]-Rs[i])*F[i]/(F[i]-F[i+1]))
    return np.array(out)
def run(w,C,R0,Me,N,sub=10,seed=0,sigma=0.0):
    """lab-time integration; tick when proper time crosses an integer."""
    rng=np.random.default_rng(seed); L=int(8*Me)+10; H=np.zeros((L,3)); nf=0
    x=np.array([R0,0.]); v=np.array([0.,w*R0]); dt=1/sub; t=0.; ptime=0.; X=[]
    while t<N:
        for _ in range(sub):
            v=v-0.5*dt*w*w*x; x=x+dt*v; v=v-0.5*dt*w*w*x
            if sigma: v=v+sigma*np.sqrt(dt)*rng.normal(0,1,2)
            t+=dt; ptime+=dt*np.sqrt(max(1-(v@v)/C2,1e-6))
            if ptime>=1.0:
                ptime-=1.0
                if nf:
                    P=H[:nf]; dv=x-P[:,:2]; d=np.hypot(dv[:,0],dv[:,1])+1e-12; s=t-P[:,2]
                    v=v-C*((dhdd(d,s,Me)/d)[:,None]*dv).sum(0)
                H=np.roll(H,1,0); H[0]=(x[0],x[1],t); nf=min(nf+1,L)
        X.append(x.copy())
    return np.array(X)
if __name__=="__main__":
    hb=C2/(2*np.pi)
    for Me in [10,40,160]:
        for w in [0.08,0.12]:
            Rs=np.arange(0.1,min(3.0,0.98*np.sqrt(C2)/w),0.002); st=stable(w,Me,Rs)
            print('Me',Me,'w',w,'stable R',st.round(3),' w*R^2/(hbar/m)',(w*st**2/hb).round(2))
