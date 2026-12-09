import numpy as np, json
from scipy.ndimage import map_coordinates
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
def run(n,th,s,N,T=20):
    C=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); x=np.arange(N)-N/2; X,Y=np.meshgrid(x,x,indexing='ij'); r=np.hypot(X,Y)
    f=np.exp(-r**2/(2*s**2))*(r/np.sqrt(r**2+9))**abs(n)*np.exp(1j*n*np.arctan2(Y,X)); p=np.stack([f,1j*f],2); p/=np.sqrt((np.abs(p)**2).sum())
    Jx=np.zeros((N,N)); Jy=np.zeros((N,N)); R=np.zeros((N,N))
    for t in range(T):
        p=p@C.T; a=np.abs(p)**2; jx=a[:,:,0]-a[:,:,1]; p=np.stack([np.roll(p[:,:,0],1,0),np.roll(p[:,:,1],-1,0)],2)
        p=p@C.T; p=p@H.T; a=np.abs(p)**2; jy=a[:,:,0]-a[:,:,1]; p=np.stack([np.roll(p[:,:,0],1,1),np.roll(p[:,:,1],-1,1)],2); p=p@H.T
        if t>=1: Jx+=jx; Jy+=jy; R+=(np.abs(p)**2).sum(2)
    return Jx/np.maximum(R,1e-30),Jy/np.maximum(R,1e-30)
def circ(vx,vy,rad,N,K=720):
    a=np.linspace(0,2*np.pi,K,endpoint=False); px=rad*np.cos(a)+N/2; py=rad*np.sin(a)+N/2
    return float(((-np.sin(a))*map_coordinates(vx,[px,py],order=1)+np.cos(a)*map_coordinates(vy,[px,py],order=1)).sum()*rad*2*np.pi/K)
if __name__=="__main__":
    M={0.15:0.3112,0.3:0.6851}; out={}; S1=S2=True; s2v={}
    for th,s in [(0.15,18),(0.15,32),(0.3,18),(0.3,32)]:
        N=128 if s<30 else 160; m=M[th]; G={n:run(n,th,s,N) for n in [0,1,-1]}
        for fr in [0.6,0.8]:
            rad=fr*s; g0=circ(*G[0],rad,N); gp=circ(*G[1],rad,N); gm=circ(*G[-1],rad,N)
            spin_pred=2*np.pi*rad**2/(m*s**2); conv=(gp-gm)/2; q=2*np.pi/m
            ok1=abs(g0/spin_pred-1)<=0.15; ok2=abs(conv/q-1)<=0.10; S1&=ok1; S2&=ok2; s2v[(th,s,fr)]=conv
            out[f'{th}_{s}_{fr}']=dict(g0=g0,spin_pred=spin_pred,conv=conv,q=q)
            print('theta',th,'s',s,'r',rad,'| no-swirl %.2f vs spin law %.2f (%s) | (G+ - G-)/2 %.2f vs h/m %.2f (%s)'%(g0,spin_pred,ok1,conv,q,ok2))
    rat=[s2v[(0.15,s,0.8)]/s2v[(0.3,s,0.8)] for s in [18,32]]; S3=all(abs(x/2.201-1)<=0.10 for x in rat)
    print('mass-ratio check',np.round(rat,3),'target 2.201'); print('S1',S1,'S2',S2,'S3',S3,'PASS',S1 and S2 and S3)
    json.dump(dict(out=out,ratios=rat,S=[bool(S1),bool(S2),bool(S3)]),open('spinor_results.json','w'))
    