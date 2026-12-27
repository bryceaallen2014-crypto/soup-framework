"""Can a lock to the grain tick hide a fast pull (S10e) and still let the twist drift after recombination? Paper check, not blind.
Near a lock the visible angle p obeys  p'' + 3H p' + (L/f^2) sin p = F/f^2   (L = lock strength, F = pull, energy densities)."""
import numpy as np
from scipy.integrate import solve_ivp
H0=1.44e-42; Hr=H0*np.sqrt(.315*1091**3+9.2e-5*1091**4); F=3*(2.435e18*H0)**2*.685
print('boundary tension %.1e GeV^4; expansion rate at recombination %.1e GeV'%(F,Hr))
for f in (4e7,4e10):
    m=np.sqrt(F)/f; print('f=%.0e: lock that holds the full pull rings at %.1e GeV = %.0e x expansion at recombination -> settled at T ~ %.1e eV (light freed at 0.26 eV)'%(f,m,m/Hr,1e9*np.sqrt(m*1.22e19/(1.66*np.sqrt(3.4)))))
    print('          strongest lock still soft after recombination: %.1e of the tension'%((Hr*f)**2/F))
print('lag route: turn < quarter turn -> link c >= %.1e (alpha/2pi = 1.2e-3)'%(4.9e-3/(np.pi/2)))
# retrapping: start spinning fast; drag g=3H/m constant; does it fall into the lock when pulled with F/L = x ?
def caught(x,g):
    s=solve_ivp(lambda t,y:[y[1],-g*y[1]-np.sin(y[0])+x],[0,40/g],[0,4+2*x/g],rtol=1e-8,atol=1e-9); return abs(s.y[1,-1])<0.3*x/g and abs(s.y[1,-200:]).max()<0.5
for g in (.2,.1,.05,.02):
    lo,hi=0,1
    for _ in range(12):
        x=(lo+hi)/2; lo,hi=(x,hi) if caught(x,g) else (lo,x)
    print('drag/ringing %.2f: spinning twist is caught only if pull/lock < %.3f (theory 4g/pi = %.3f)'%(g,lo,4*g/np.pi))
