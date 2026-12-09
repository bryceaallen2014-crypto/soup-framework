# POST HOC (not scored): does the junction charge depend on how the arms attach (pattern offset at the centre)?
import numpy as np, json, ystring as Y
res={}
for off in (0,1,2):
    L=400;N=1+3*L;H=np.zeros((N,N));arm=np.zeros(N,int)-1;pos=np.zeros(N,int)
    for k in range(3):
        prev=0
        for s in range(1,L+1):
            i=1+k*L+(s-1);arm[i]=k;pos[i]=s;th=4*np.pi/3 if s>200 else 0
            t=1+0.4*np.cos(2*np.pi*(s-1+off)/3+th);H[prev,i]=H[i,prev]=-t;prev=i
    Qj,Qw,mu,n,lev=Y.charges(H,arm,pos,[0,1,2])
    res[off]=dict(Qj=Qj,Qj_mod1=Qj%1,Qw=Qw)
print(json.dumps(res,indent=1)); json.dump(res,open('ystring_posthoc.json','w'),indent=1)
