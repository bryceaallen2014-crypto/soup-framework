"""Each point's scale factor obeys a'' + w^2 (1 + eps*xi(t)) a = 0 (Wang-Zhu-Unruh), xi = OU noise.
Many independent points; measure net growth rate of (a) typical point <ln A>, (b) averaged volume ln<A^3>/3."""
import numpy as np, sys, json
def run(eps, tc, N=20000, T=None, dt=0.02, seed=0):
    rng=np.random.default_rng(seed)
    w=1.0
    lam_est=eps**2/8*2*tc/(1+(2*w*tc)**2)  # weak-noise Lyapunov estimate (Stratonovich)
    if T is None: T=8/lam_est
    nst=int(T/dt); rec=max(1,nst//800)
    ph=rng.uniform(0,2*np.pi,N); x=np.cos(ph); v=-w*np.sin(ph)
    xi=rng.normal(size=N); dec=np.exp(-dt/tc); kick=np.sqrt(1-dec**2)
    t_rec=[];lnA=[];lnV=[]
    for s in range(nst):
        # leapfrog with time-varying frequency
        W2=w**2*(1+eps*xi)
        v-=0.5*dt*W2*x; x+=dt*v
        xi=xi*dec+kick*rng.normal(size=N)
        W2=w**2*(1+eps*xi); v-=0.5*dt*W2*x
        if s%rec==0:
            A=np.sqrt(x**2+(v/w)**2); l=np.log(A)
            t_rec.append((s+1)*dt); lnA.append(l.mean())
            m=l.max(); lnV.append((m*3+np.log(np.mean(np.exp(3*(l-m)))))/3)
    return np.array(t_rec),np.array(lnA),np.array(lnV),lam_est
if __name__=='__main__':
    out={}
    for eps,tc in [(0.3,1.0),(0.3,0.3),(0.5,1.0)]:
        t,la,lv,le=run(eps,tc)
        out['%g_%g'%(eps,tc)]=dict(t=t.tolist(),lnA=la.tolist(),lnV=lv.tolist(),lam_est=le)
        print(eps,tc,'est lam',le,'final slopes', np.polyfit(t[-200:],la[-200:],1)[0], np.polyfit(t[-200:],lv[-200:],1)[0],flush=True)
    json.dump(out,open('wzu.json','w'))
