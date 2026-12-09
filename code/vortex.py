import numpy as np, json
from scipy.ndimage import map_coordinates
N=128; th=0.15; m=0.3112; C=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); H=np.array([[1,1],[1,-1]])/np.sqrt(2)
x=np.arange(N)-N/2; X,Y=np.meshgrid(x,x,indexing='ij'); r=np.hypot(X,Y); phi=np.arctan2(Y,X)
def state(n):
    f=np.exp(-r**2/(2*25**2))*(r/np.sqrt(r**2+9))**abs(n)*np.exp(1j*n*phi)
    p=np.stack([f,1j*f],2)/np.sqrt(2); return p/np.sqrt((np.abs(p)**2).sum())
def run(n,T=20):
    p=state(n); Jx=np.zeros((N,N)); Jy=np.zeros((N,N)); R=np.zeros((N,N))
    for t in range(T):
        p=p@C.T; a=np.abs(p)**2; jx=a[:,:,0]-a[:,:,1]; p=np.stack([np.roll(p[:,:,0],1,0),np.roll(p[:,:,1],-1,0)],2)
        p=p@C.T; p=p@H.T; a=np.abs(p)**2; jy=a[:,:,0]-a[:,:,1]; p=np.stack([np.roll(p[:,:,0],1,1),np.roll(p[:,:,1],-1,1)],2); p=p@H.T
        if t>=1: Jx+=jx; Jy+=jy; R+=(np.abs(p)**2).sum(2)
    return Jx/np.maximum(R,1e-30), Jy/np.maximum(R,1e-30)
def circ(vx,vy,rad,K=720):
    a=np.linspace(0,2*np.pi,K,endpoint=False); px=rad*np.cos(a)+N/2; py=rad*np.sin(a)+N/2
    ux=map_coordinates(vx,[px,py],order=1); uy=map_coordinates(vy,[px,py],order=1)
    return float(((-np.sin(a))*ux+np.cos(a)*uy).sum()*rad*2*np.pi/K)
q=2*np.pi/m; out={}
for n in [1,2,-1,0]:
    vx,vy=run(n); G={rad:circ(vx,vy,rad) for rad in [8,12,16,20]}; out[n]=G
    print('n',n,' Gamma:',{k:round(v,3) for k,v in G.items()},' target',round(q*n,3))
V1=all(abs(out[1][r]/q-1)<=0.05 for r in [8,12,16,20]); V2=all(abs(out[2][r]/(2*q)-1)<=0.05 for r in [12,16,20])
V3=all(abs(out[-1][r]/(-q)-1)<=0.05 for r in [8,12,16,20]); V4=all(abs(out[0][r])<0.5 for r in [8,12,16,20])
print('V1',V1,'V2',V2,'V3',V3,'V4',V4,'PASS',V1 and V2 and V3 and V4)
json.dump(dict(Gamma={str(k):v for k,v in out.items()},target=q,V=[V1,V2,V3,V4]),open('vortex_results.json','w'))
