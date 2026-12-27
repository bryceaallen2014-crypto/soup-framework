"""Matter as weak points in an over-stretched balloon (S63) + the translation reactor (S10f motor). Paper sizes, not blind."""
import numpy as np, os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'washout.py')).read().split("if __name__")[0].split("MP=1.22e19"); exec("K=0.331\nMP=1.22e19"+src[1])
g=106.75; H=lambda T:1.66*np.sqrt(g)*T*T/MP; s=lambda T:2*np.pi**2/45*g*T**3
yB=8.7e-11
for n,y in (('one opening = one unit of B-L',yB*79/28),('one opening = one third (n=1)',3*yB*79/28)):
    for v in (1,1/np.sqrt(3),0.1): # one opening relieves a patch of radius v/H
        for lab,vol in (('(v/H)^3',1),('sphere',4*np.pi/3)):
            # n = (H/v)^3/vol ; n/s=y
            T=(y*vol*v**3*2*np.pi**2/45*g)**(1/3)*MP/(1.66*np.sqrt(g)); print(f'{n:32s} relief speed {v:.2f}c {lab:8s}: burst at T = {T:.1e} GeV')
G=[(a,b,t) for a in np.geomspace(2.5e3,2e4,4) for b in (1e8,3e8,7e8) for t in np.geomspace(1e-7,0.3,10)]
for sc in (.1,1,10):
    S=[]
    for Mf,Mp,tau in G:
        c=np.sqrt(0.3*(Mp/7e8)**4*(2e3/Mf)**5/tau)
        if c>1: continue
        lt=np.linspace(np.log(1e12),np.log(130),800); S.append(np.exp(-min(700,sum(rate(np.exp(l),Mf,Mp,c,sc)/Hub(np.exp(l)) for l in lt)*(lt[0]-lt[1]))))
    S=np.array(S); print('fix (a), rates x%g: P12 points keeping >10%% of the matter: %d of %d ; best survivor keeps %.2g'%(sc,(S>.1).sum(),len(S),S.max()))
yr=4.35e17; m=1.5e-10; print('reactor power needed per nucleon <= %.0e W ; ceiling from Earth heat (47 TW / 3.6e51 nucleons) %.1e W'%(2e-15*m/yr,4.7e13/3.6e51))
