import math, numpy as np
from scipy.integrate import solve_ivp
# reps: (name, kind 'F' Weyl / 'S' complex scalar, dim3, dim2, Y, copies)
C3={1:0,3:4/3,8:3}; S3={1:0,3:1/2,8:3}; C2={1:0,2:3/4,3:2}; S2={1:0,2:1/2,3:2}
def coeffs(reps):
    b=np.zeros(3); B=np.zeros((3,3)); CG=[0,2,3]
    b+= [0,-22/3,-11]; B[1,1]+=-34/3*4; B[2,2]+=-34/3*9
    for (n,k,d3,d2,Y,c) in reps:
        S=[3/5*Y*Y*d3*d2, S2[d2]*d3, S3[d3]*d2]
        Cr=[3/5*Y*Y, C2[d2], C3[d3]]
        if k=='F':
            b+=c*2/3*np.array(S)
            for i in range(3):
                for j in range(3): B[i,j]+=c*S[i]*(2*Cr[j]+(10/3*CG[i] if i==j else 0))
        else:
            b+=c*1/3*np.array(S)
            for i in range(3):
                for j in range(3): B[i,j]+=c*S[i]*(4*Cr[j]+(2/3*CG[i] if i==j else 0))
    return b,B
SM=[('Q','F',3,2,1/6,3),('u','F',3,1,-2/3,3),('d','F',3,1,1/3,3),('L','F',1,2,-1/2,3),('e','F',1,1,1,3),('H','S',1,2,1/2,1)]
b,B=coeffs(SM); print('SM b',b.round(3)); print('SM B',B.round(3))
NEW=[('Q','F',3,2,1/6,1),('Qbar','F',3,2,-1/6,1),('O','F',8,1,0,1),('T','S',1,3,0,1)]
LQ=[('LQ','S',3,1,-1/3,1)]
ct=np.array([17/10,3/2,2])
def run(MB,MLQ):
    def rhs(t,y):
        mu=91.1876*math.exp(t); reps=SM+(NEW if mu>MB else [])+(LQ if mu>MLQ else [])
        bb,BB=coeffs(reps); a=1/np.array(y[:3]); yt2=y[3]
        d=-bb/(2*math.pi)-(BB@a)/(8*math.pi**2)+ct*yt2/(16*math.pi**3)
        g2=4*math.pi*a; dyt=yt2/(8*math.pi**2)*(4.5*yt2-17/20*g2[0]-9/4*g2[1]-8*g2[2])
        return list(d)+[dyt]
    L=math.log(5.8e18/91.1876)
    s=solve_ivp(rhs,[0,L],[59.0,29.6,8.47,0.94**2],rtol=1e-8,max_step=0.05)
    return s.y[:3,-1]
for MB in (2.5e3,5e3,2e4):
  for MLQ in (1e8,7e8):
    a=run(MB,MLQ); print(f'MB={MB:.1e} MLQ={MLQ:.0e}: 1/a={a.round(2)} spread={np.abs(a-a.mean()).max():.2f} mean={a.mean():.1f}')
