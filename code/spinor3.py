import numpy as np, json
from spinor import circ
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
def project(p,th,N):
    k=2*np.pi*np.fft.fftfreq(N); KX,KY=np.meshgrid(k,k,indexing='ij'); c,s=np.cos(th),np.sin(th)
    C=np.array([[c,-s],[s,c]]); F=np.stack([np.fft.fft2(p[:,:,0]),np.fft.fft2(p[:,:,1])],2)
    # build U(k) per k: Sy' C Sx C with Sx=diag(e^-ikx,e^ikx), Sy'=H diag(e^-iky,e^iky) H
    ex=np.exp(-1j*KX); ey=np.exp(-1j*KY)
    Sx=np.zeros((N,N,2,2),complex); Sx[...,0,0]=ex; Sx[...,1,1]=np.conj(ex)
    Sy=np.zeros((N,N,2,2),complex); Sy[...,0,0]=ey; Sy[...,1,1]=np.conj(ey); Sy=H@Sy@H
    U=Sy@C@Sx@C; w,V=np.linalg.eig(U); E=-np.angle(w); i=np.argmax(E,axis=-1)
    v=np.take_along_axis(V,i[...,None,None],axis=-1)[...,0]            # upper eigenvector per k
    amp=(np.conj(v)*F).sum(-1); F2=amp[...,None]*v
    q=np.stack([np.fft.ifft2(F2[...,0]),np.fft.ifft2(F2[...,1])],2); return q/np.sqrt((np.abs(q)**2).sum())
def run(n,th,s,N,T=20):
    C=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); x=np.arange(N)-N/2; X,Y=np.meshgrid(x,x,indexing='ij'); r=np.hypot(X,Y)
    f=np.exp(-r**2/(2*s**2))*(r/np.sqrt(r**2+9))**abs(n)*np.exp(1j*n*np.arctan2(Y,X)); p=project(np.stack([f,1j*f],2)/np.sqrt(2),th,N)
    Jx=np.zeros((N,N)); Jy=np.zeros((N,N)); R=np.zeros((N,N))
    for t in range(T):
        p=p@C.T; a=np.abs(p)**2; jx=a[:,:,0]-a[:,:,1]; p=np.stack([np.roll(p[:,:,0],1,0),np.roll(p[:,:,1],-1,0)],2)
        p=p@C.T; p=p@H.T; a=np.abs(p)**2; jy=a[:,:,0]-a[:,:,1]; p=np.stack([np.roll(p[:,:,0],1,1),np.roll(p[:,:,1],-1,1)],2); p=p@H.T
        if t>=1: Jx+=jx; Jy+=jy; R+=(np.abs(p)**2).sum(2)
    return Jx/np.maximum(R,1e-30),Jy/np.maximum(R,1e-30)
if __name__=="__main__":
    ME={0.15:0.3112,0.3:0.6851}; Q1=True; vals={0.15:[],0.3:[]}; out={}
    for th in [0.15,0.3]:
        for s in [40,48]:
            N=224 if s==40 else 256; Gp=run(1,th,s,N); Gm=run(-1,th,s,N); G0=run(0,th,s,N)
            for fr in [0.6,0.8]:
                rad=fr*s; c=(circ(*Gp,rad,N)-circ(*Gm,rad,N))/2; q=2*np.pi/ME[th]; Q1&=abs(c/q-1)<=0.03; vals[th].append(c)
                g0=circ(*G0,rad,N); out[f'{th}_{s}_{fr}']=dict(packet=c,control=g0)
                print('theta',th,'s',s,'r %.1f'%rad,' packet %.3f vs h/m_eff %.3f (%+.2f%%)   n=0 control %.3f'%(c,q,100*(c/q-1),g0))
    Q2=all(max(v)/min(v)<=1.02 for v in vals.values())
    print('Q1',Q1,'Q2',Q2,'PASS',Q1 and Q2); json.dump(dict(out=out,Q=[bool(Q1),bool(Q2)]),open('spinor3_results.json','w'))
