import numpy as np, json
def win(d,R=30,w=3): return 0.5*(1-np.tanh((d-R)/w))
def build_Y(jumps,L=400,wall=200,d=0.4):
    N=1+3*L; H=np.zeros((N,N)); arm=np.zeros(N,int)-1; pos=np.zeros(N,int)
    for k in range(3):
        prev=0
        for s in range(1,L+1):
            i=1+k*L+(s-1); arm[i]=k; pos[i]=s
            th=jumps[k] if s>wall else 0
            t=1+d*np.cos(2*np.pi*(s-1)/3+th)
            H[prev,i]=H[i,prev]=-t; prev=i
    return H,arm,pos
def charges(H,arm,pos,walls,wall=200):
    e,v=np.linalg.eigh(H)
    # lowest gap: largest spacing among the lowest ~40% of spectrum (bulk lower band = 1/3 of states)
    N=len(e); lo=int(0.25*N); hi=int(0.45*N); k=lo+np.argmax(np.diff(e[lo:hi])); 
    # use bulk band edges: gap between band 1 top and band 2 bottom; mid of the biggest gap near 1/3 filling
    mu=0.5*(e[k]+e[k+1]); occ=e<mu; rho=(v[:,occ]**2).sum(1); dr=rho-1/3
    Qj=float(np.sum(win(pos)*dr))
    Qw=[float(np.sum(win(np.abs(pos-wall))*dr*(arm==a))) for a in range(len(walls))]
    ingap=[float(x) for x in e if abs(x-mu)<0.5*(e[k+1]-e[k])*0.999 and False]
    return Qj,Qw,float(mu),int(occ.sum()),[float(x) for x in e[k-3:k+5]]
Hy,arm,pos=build_Y([4*np.pi/3]*3); Qj,Qw,mu,nocc,lev=charges(Hy,arm,pos,[0,1,2])
# meson: single chain, quark wall at 200, antiquark wall (back) at 600
L=800;d=0.4;H=np.zeros((L,L))
for s in range(L-1):
    th=0 if s<200 else (4*np.pi/3 if s<600 else 4*np.pi/3+2*np.pi/3)
    H[s,s+1]=H[s+1,s]=-(1+d*np.cos(2*np.pi*s/3+th))
e,v=np.linalg.eigh(H); k=int(0.25*L)+np.argmax(np.diff(e[int(0.25*L):int(0.45*L)])); mu2=0.5*(e[k]+e[k+1])
rho=(v[:,e<mu2]**2).sum(1)-1/3; x=np.arange(L)
Qm=[float(np.sum(win(abs(x-200))*rho)),float(np.sum(win(abs(x-600))*rho))]
m=lambda q:q%1
Y1=all(abs(m(q)-2/3)<0.05 for q in Qw); Y2=min(m(Qj),1-m(Qj))<0.05
M1=abs(m(Qm[0])-2/3)<0.05 and abs(m(Qm[1])-1/3)<0.05
out=dict(mu=mu,levels_near_mu=lev,Q_junction=Qj,Q_walls=Qw,Q_total=Qj+sum(Qw),Y1='PASS' if Y1 else 'FAIL',Y2='PASS' if Y2 else 'FAIL',
 meson_walls=Qm,meson_sum=sum(Qm),M1='PASS' if M1 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('ystring.json','w'),indent=1)
