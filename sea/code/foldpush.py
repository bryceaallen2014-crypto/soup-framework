"""Every knot folds steadily and nudges the twist (S10f). Push ~ number density of net knots ~ a^-3. Paper sizes, not blind."""
import numpy as np
H0=1.44e-42; Om,Or=.315,9.2e-5; x=np.linspace(np.log(1e-9),0,400001); a=np.exp(x); H=H0*np.sqrt(Om/a**3+Or/a**4+1-Om-Or); dx=x[1]-x[0]
t=np.cumsum(1/H)*dx; rate=t/a**3                      # a^3 th' = K*t
turn=np.cumsum(rate/H)*dx; T=lambda A:turn[-1]-np.interp(np.log(A),x,turn)
rec,rei=T(1/1091),T(1/9); print('share of rotation seen by reionisation light (z=8): %.2f ; by light from z=2: %.2f, z=0.5: %.2f'%(rei/rec,T(1/3)/rec,T(1/1.5)/rec))
nB=0.25*(1.973e-16)**3                                # net baryons today, GeV^3
for n,c in (('c=1',1),('c=alpha/2pi',7.297e-3/2/np.pi)):
    K=4.9e-3/c/rec; print(n,'K=%.1e GeV^2, turn %.2g rad = %.2g whole folds of the cosmic twist'%(K,4.9e-3/c,4.9e-3/c/2/np.pi))
    for f in (4e7,1e9,4e10):
        if f<3.5e10*c: continue
        q=K*f*f/nB; r=2*(q/f)**2*(2.435e18/0.938)**2     # scalar force / gravity between nucleons (B-coupled)
        print('   f=%.0e: nudge %.1e GeV per nucleon; extra force / gravity %.1e; metal-vs-metal difference ~%.0e (limit ~3e-15); energy given up over cosmic age %.0e of mass'%(f,q,r,r*1e-3,q*4.9e-3/c/0.938))
