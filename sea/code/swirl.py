"""How strong must a swirl be to give boiling bubbles one hand? (S63a) Paper estimate, not blind.
Hand bias d = tanh(W/T): W = swirl rate round the stem, one twist per bubble. Net matter = d x bubbles."""
import numpy as np
from scipy.optimize import brentq
MP=1.22e19; h=1.66*np.sqrt(106.75)/MP; s=2*np.pi**2/45*106.75; y=8.7e-11*79/28
def net(T,x,k,v):
    S=4*np.log(1/(h*T)); return np.tanh(x*h*T)*(k*S)**3/8/np.pi*(h*T*T/v)**3/(s*T**3)
for v in (.58,.1,.01):
    print('relief %.2fc:'%v,*['W=%gH -> burst %.1e-%.1e GeV, bias %.0e'%(x,*sorted(brentq(lambda T:np.log(net(T,x,k,v)/y),1e9,3e16) for k in (1,3)),x*h*brentq(lambda T:np.log(net(T,x,2,v)/y),1e9,3e16)) for x in (.01,1,100)],sep='\n   ')
T=brentq(lambda T:np.log(net(T,1,2,.58)/y),1e9,3e16)
L=1/(h*T*T)*(T/2.35e-13)*(106.75/3.91)**(1/3)*1.973e-16; N=(4.4e26/L)**3*4.19
print('patch size today %.1f m; patches in the visible universe %.0e; if each patch chose its own hand, leftover fraction %.0e'%(L,N,N**-.5))
f=np.sqrt(y*s*T**3/(h*T*T)); r=2.5e-15*(f/4e10)**2
print('if the swirl itself must supply the twists: stiffness f >= %.1e GeV -> S10f extra force %.0e of gravity (c=alpha/2pi), metal difference ~%.0e vs limit ~3e-15'%(f,r,r*1e-3))
print('swirl left at 130 GeV, bias %.0e (S10b needed 3e-8)'%(h*T*(130/T)**2))
