import numpy as np, json
def win(d,R,w=3): return 0.5*(1-np.tanh((d-R)/w))
L=300;N=6*L;tx=0.3
H=np.zeros((N,N)); dist=np.zeros(N); strand=np.zeros(N,int)
# site index g = k*2L + u, u in [0,2L): out (u<L) distance u+1 from centre; back distance 2L-u
th_acc=0.0; s=0
for g in range(N):
    k,u=divmod(g,2*L); dist[g]=u+1 if u<L else 2*L-u; strand[g]=2*k+(u>=L)
for g in range(N):
    k,u=divmod(g,2*L); jumps=k*(4*np.pi/3)+(4*np.pi/3 if u>=L else 0)
    t=1+0.4*np.cos(2*np.pi*g/3+jumps); h=(g+1)%N; H[g,h]=H[h,g]=-t
# cross-talk near centre: site at distance d on strand a couples to site at same distance on every other strand
cen=[g for g in range(N) if dist[g]<=15]
for a in cen:
    for b in cen:
        if a<b and strand[a]!=strand[b] and dist[a]==dist[b] and H[a,b]==0: H[a,b]=H[b,a]=-tx
e,v=np.linalg.eigh(H); lo,hi=int(.25*N),int(.45*N); k=lo+np.argmax(np.diff(e[lo:hi])); mu=.5*(e[k]+e[k+1])
rho=(v[:,e<mu]**2).sum(1)-1/3
Qc=float(np.sum(win(dist,40)*rho))
tips=[]
for kk in range(3):
    m=(np.arange(N)//(2*L)==kk); tips.append(float(np.sum(win(L+0.5-dist,40)*rho*m)))
C1=all(abs(q%1-2/3)<0.05 for q in tips); C2=min(Qc%1,1-Qc%1)<0.05
out=dict(N_occ=int((e<mu).sum()),N_over_3=N/3,Q_centre=Qc,Q_tips=tips,Q_total=float(rho.sum()),C1='PASS' if C1 else 'FAIL',C2='PASS' if C2 else 'FAIL',
 gap=[float(e[k]),float(e[k+1])])
print(json.dumps(out,indent=1)); json.dump(out,open('onethread.json','w'),indent=1)
