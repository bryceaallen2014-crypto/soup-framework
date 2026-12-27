"""Fed twist (S10c), paper-level sizes, NOT blind. th' = twist rate; need 3.5 keV at 130 GeV AND c*(turn since recombination)=4.9e-3 rad."""
import numpy as np, os
from scipy.integrate import quad
need=4.9e-3; H0=1.44e-42; Om,Or=0.315,9.2e-5; H=lambda a:H0*np.sqrt(Om/a**3+Or/a**4+1-Om-Or)   # GeV
ar=1/1091; T0=2.35e-13; aew=(T0/130)*(3.91/106.75)**(1/3); w0=3.5e-6; zr=8; are=1/(1+zr)
turn=lambda f,a1,a2=1:quad(lambda x:f(np.exp(x))/H(np.exp(x)),np.log(a1),np.log(a2),limit=300)[0]
lock=lambda a:w0*(a/aew)**-3
print('locked only: turn %.1e rad'%turn(lock,ar))
for c,l in ((1,'c=1'),(7.297e-3/2/np.pi,'c=alpha/2pi')):
    D=need/c; print('==',l,'turn needed %.2g rad'%D)
    lo,hi=0,2
    for _ in range(60):
        e=(lo+hi)/2; lo,hi=(e,hi) if turn(lambda a:w0*(a/aew)**(e-3),ar)<D else (lo,e)
    f=lambda a:w0*(a/aew)**(e-3); print(' F2 proportional feed: spin gained per e-fold %.2f; total spin x%.0f by recombination; share seen by reionisation light %.4f'%(e,(ar/aew)**e,turn(f,are)/turn(f,ar)))
    # F1 constant push P=F/f^2: a^3 th' = P * int a^3 dt
    g=lambda a:turn(lambda x:(x/a)**3,1e-9,a); A=np.geomspace(1e-5,1,300); G=np.array([g(a) for a in A]); gi=lambda a:np.interp(np.log(a),np.log(A),G)
    P=D/turn(gi,ar); print(' F1 steady push: P=%.1e GeV^2; rate today %.1e GeV = %.1e H0; share seen by reionisation light %.3f'%(P,P*g(1),P*g(1)/H0,turn(gi,are)/turn(gi,ar)))
    print('    push at 130 GeV adds rate %.1e GeV (needed 3.5e-6)'%(P*0.4*1/(2*1.4e-18*130**2)))
    for f_ in (4e10,): print('    f=%.0e: dark-energy change %.1e of dark energy; light-axion limit needs f > %.1e GeV'%(f_,P*f_**2*D/(3*(2.435e18*H0)**2*0.685),2*c/5.7e-11))
k=w0/(1.4e-18*130**2); print('rate proportional to expansion: turn %.1e rad -> excluded'%turn(lambda a:k*H(a),ar))
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'washout.py')).read().split("if __name__")[0].split("MP=1.22e19"); exec("K=0.331\nMP=1.22e19"+src[1])
G=[(a,b,t) for a in np.geomspace(2.5e3,2e4,4) for b in (1e8,3e8,7e8) for t in np.geomspace(1e-7,0.3,10)]
for e in (0,0.2,0.44):
    def m(Mf,Mp,tau,Ts,Tst):
        gg=np.sqrt(0.3*(Mp/7e8)**4*(2e3/Mf)**5/tau)
        if gg>1: return None
        Y=0;lt=np.linspace(np.log(Tst),np.log(130),400);h=lt[0]-lt[1]
        for l in lt: T=np.exp(l);eq=K*(min(T,Ts)/130)**(2-e);Y=eq+(Y-eq)*np.exp(-min(rate(T,Mf,Mp,gg,1)/Hub(T)*h,700))
        return Y
    r={c:[x for x in (m(*p,1e5,c) for p in G) if x is not None] for c in (1e5,1e6,1e8)}; print('too-much-matter check, feed %.2f:'%e,{('%.0e'%c):round(float(np.mean(np.array(v)<=1)),2) for c,v in r.items()})
