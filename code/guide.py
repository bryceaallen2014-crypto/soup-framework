import numpy as np, json, math
Lb=128.0; n=256; dx=Lb/n; x=np.arange(n)*dx; X,Y=np.meshgrid(x,x,indexing='ij')
k1=2*np.pi*np.fft.fftfreq(n,dx); KX,KY=np.meshgrid(k1,k1,indexing='ij'); K2=KX**2+KY**2
def pair_phase():
    xv,yv,xa=32.0,64.0,96.0
    th=np.arctan2(Y-yv,X-xv)-np.arctan2(Y-yv,X-xa)
    return th
def relax(psi,steps=1500,dt=0.05):
    for _ in range(steps):
        psi=np.fft.ifft2(np.exp(-0.5*K2*dt/2)*np.fft.fft2(psi))
        psi=psi*np.exp(-(np.abs(psi)**2-1)*dt)
        psi=np.fft.ifft2(np.exp(-0.5*K2*dt/2)*np.fft.fft2(psi))
        # keep phase winding: re-impose phase, keep modulus
        psi=np.abs(psi)*np.exp(1j*ph0)
        psi/=np.sqrt(np.mean(np.abs(psi)**2))
    return psi
ph0=pair_phase(); psi0=relax(np.exp(1j*ph0)*np.ones((n,n)))
def track(psi,guess):
    r=np.abs(psi)**2; gx,gy=guess
    ix=int(round(gx/dx))%n; iy=int(round(gy/dx))%n; w=8
    sub=np.array([[r[(ix+i)%n,(iy+j)%n] for j in range(-w,w+1)] for i in range(-w,w+1)])
    i,j=np.unravel_index(np.argmin(sub),sub.shape)
    # parabolic sub-grid
    def para(a,b,c): d=a-2*b+c; return 0.0 if d==0 else 0.5*(a-c)/d
    oi=para(sub[max(i-1,0),j],sub[i,j],sub[min(i+1,2*w),j]); oj=para(sub[i,max(j-1,0)],sub[i,j],sub[i,min(j+1,2*w)])
    return ((ix+i-w+oi)*dx, (iy+j-w+oj)*dx)
def run(nflow,T=120.0,dt=0.01):
    kf=2*np.pi*nflow/Lb; psi=psi0*np.exp(1j*kf*X); half=np.exp(-0.5j*K2*dt/2)
    pv=(32.0,64.0); pa=(96.0,64.0); tr=[]
    for s in range(int(T/dt)):
        psi=np.fft.ifft2(half*np.fft.fft2(psi)); psi=psi*np.exp(-1j*(np.abs(psi)**2-1)*dt); psi=np.fft.ifft2(half*np.fft.fft2(psi))
        if s%100==0:
            pv=track(psi,pv); pa=track(psi,pa); tr.append((s*dt,pv[0],pv[1],pa[0],pa[1]))
    tr=np.array(tr)
    def unwrap(a): return np.unwrap(a*2*np.pi/Lb)*Lb/(2*np.pi)
    m=(tr[:,0]>=20)
    vx_v=np.polyfit(tr[m,0],unwrap(tr[:,1])[m],1)[0]; vy_v=np.polyfit(tr[m,0],unwrap(tr[:,2])[m],1)[0]
    vx_a=np.polyfit(tr[m,0],unwrap(tr[:,3])[m],1)[0]; vy_a=np.polyfit(tr[m,0],unwrap(tr[:,4])[m],1)[0]
    return dict(v_s=kf,vx_vortex=float(vx_v),vx_anti=float(vx_a),vy_vortex=float(vy_v),vy_anti=float(vy_a))
res={}
for nf in (0,1,2,3):
    res[nf]=run(nf); print(res[nf],flush=True)
dev=[max(abs(res[nf]['vx_vortex']/res[nf]['v_s']-1),abs(res[nf]['vx_anti']/res[nf]['v_s']-1)) for nf in (1,2,3)]
out=dict(runs=res,max_rel_dev=dev,G1='PASS' if max(dev)<=0.05 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('guide.json','w'),indent=1)
