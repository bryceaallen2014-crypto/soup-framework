"""One stretched-thread process: rate on OUR clock ~ t^-q through both jobs. Which q? (paper size, not blind)"""
import numpy as np
from scipy.optimize import brentq
w0=3.5e-6; t0=1/(2*1.66*np.sqrt(106.75)*130**2/1.22e19); s=1/6.58e-25; tr,tz,tn=1.2e13*s,0.65e9*3.156e7*s,13.8e9*3.156e7*s
turn=lambda q,a,b:w0*t0**q*(a**(1-q)-b**(1-q))/(q-1)
for n,c in (('c=1',1),('c=alpha/2pi',7.297e-3/2/np.pi)):
    q=brentq(lambda q:turn(q,tr,tn)-4.9e-3/c,1.01,2); print(n,'q=%.3f'%q,'share after reionisation %.3f'%(turn(q,tz,tn)/turn(q,tr,tn)))
print('t(130 GeV)=%.1e s'%(t0/s))
