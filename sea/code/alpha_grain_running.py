import math
from scipy.integrate import solve_ivp
b=[41/10,-19/6,-7]
B=[[199/50,27/10,44/5],[9/10,35/6,12],[11/10,9/2,-26]]
ct=[17/10,3/2,2]
def rhs(t,y):
    a=[1/y[0],1/y[1],1/y[2]]; yt2=y[3]
    d=[]
    for i in range(3):
        da=b[i]+sum(B[i][j]*a[j]/(4*math.pi) for j in range(3))-ct[i]*yt2/(4*math.pi**2)*math.pi*0  # placeholder
        d.append(-da/(2*math.pi))
    # proper 2-loop with top Yukawa: d(1/a_i)/dt = -b_i/2pi - sum_j B_ij a_j/(8pi^2) + c_i yt^2/(16 pi^3)
    d=[-b[i]/(2*math.pi)-sum(B[i][j]*a[j] for j in range(3))/(8*math.pi**2)+ct[i]*yt2/(16*math.pi**3) for i in range(3)]
    g1s,g2s,g3s=[4*math.pi*x for x in a]
    dyt2=yt2/(8*math.pi**2)*(9/2*yt2-17/20*g1s-9/4*g2s-8*g3s)
    return d+[dyt2]
y0=[59.0,29.6,8.47,0.94**2]  # yt(mZ)~0.94 (approx, MSbar ~0.95-0.99 at mt)
L=math.log(5.8e18/91.1876)
s=solve_ivp(rhs,[0,L],y0,dense_output=True,rtol=1e-9)
print('grain 2-loop:',[round(v,1) for v in s.y[:3,-1]])
import numpy as np
ts=np.linspace(0,L,20000); Y=s.sol(ts)
i=np.argmin(abs(Y[1]-Y[2])); print('alpha2=alpha3 at mu = %.2e GeV, 1/alpha=%.1f'%(91.1876*math.exp(ts[i]),Y[1][i]))
print('1/alpha_Y (SM norm) at grain:', round(s.y[0,-1]*5/3,1))
