import numpy as np, json, math
from scipy.ndimage import gaussian_filter
from scipy.signal import find_peaks
K=20.46; U=1.0; c=math.sqrt(K); N=320; l=math.sqrt(K)
yy,xx=np.mgrid[0:N,0:N]
edge=20; dd=np.minimum.reduce([xx,yy,N-1-xx,N-1-yy]); gam=np.where(dd<edge,0.5*(edge-dd)/edge,0.0)
wall=((xx==160)|(xx==161))&~((np.abs(yy-130)<=6)|(np.abs(yy-190)<=6))
Uloc=np.where(wall,200.0,U)
def force(th):
    lap=np.roll(th,1,0)+np.roll(th,-1,0)+np.roll(th,1,1)+np.roll(th,-1,1)-4*th
    return K*lap-Uloc*np.sin(th)
def energy(th,p):
    gx=np.roll(th,-1,1)-th; gy=np.roll(th,-1,0)-th
    return p**2/2+K/2*(gx**2+gy**2)+Uloc*(1-np.cos(th))
dt=0.05
# settle a lump at the origin of a separate free box, then translate copies
def settle():
    Uo=U; th=4*np.exp(-((xx-160)**2+(yy-160)**2)/(3*l)**2); p=np.zeros_like(th)
    def fr(th):
        lap=np.roll(th,1,0)+np.roll(th,-1,0)+np.roll(th,1,1)+np.roll(th,-1,1)-4*th; return K*lap-Uo*np.sin(th)
    f=fr(th); sig=[]
    for s in range(int(150/dt)):
        p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5); th+=dt*p; f=fr(th); p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5)
        if s*dt>50: sig.append(th[160,160])
    sig=np.array(sig); zc=np.where((sig[:-1]<0)&(sig[1:]>=0))[0]; T=np.mean(np.diff(zc))*dt
    return th,p,2*math.pi/T
th0,p0,omega=settle()
v=0.6*c; g=1/math.sqrt(1-0.36); lam=2*math.pi*c**2/(g*omega*v); S=lam*119/60
print('omega',omega,'lambda',lam,'S',S,flush=True)
screen_acc=np.zeros(N); lands=[]; detected=0
for k,y0 in enumerate(np.linspace(130,190,24)):
    sx=70-160; sy=int(round(y0))-160
    th=np.roll(np.roll(th0,sx,1),sy,0).copy(); p=np.roll(np.roll(p0,sx,1),sy,0).copy()
    th[:, :30]=0; p[:, :30]=0
    gx=(np.roll(th,-1,1)-np.roll(th,1,1))/2; p=p-v*gx
    f=force(th); scr=np.zeros(N); landed=None
    for s in range(int(140/dt)):
        p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5); th+=dt*p; f=force(th); p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5)
        if s%4==0:
            e=energy(th,p); scr+=e[:,280]
            if landed is None and s%20==0:
                reg=e[:,200:300]; tot=reg.sum()
                if tot>1.0:
                    sm=gaussian_filter(reg,4); iy,ix=np.unravel_index(np.argmax(sm),sm.shape)
                    if ix+200>=270:
                        m=((yy[:,200:300]-iy)**2+(xx[:,200:300]-(ix+200))**2)<15**2
                        if reg[m].sum()>=0.3*tot: landed=int(iy)
                        else: landed=-1
    screen_acc+=scr
    if landed is not None and landed>=0: detected+=1; lands.append(landed)
    print(k,round(y0,1),'landed',landed,flush=True)
prof=gaussian_filter(screen_acc/24,3)
pk,_=find_peaks(prof[25:-25],prominence=0.05*prof[25:-25].max()); pk=pk+25
sp=float(np.mean(np.diff(pk))) if len(pk)>=3 else None
I3='PASS' if sp is not None and abs(sp/S-1)<=0.3 else 'FAIL'
h,edges=np.histogram(lands,bins=np.arange(0,N+16,16))
hp,_=find_peaks(np.concatenate([[0],h,[0]]),prominence=1); hp=hp-1
hsp=float(np.mean(np.diff(edges[hp])) ) if len(hp)>=3 else None
I2='PASS' if hsp is not None and abs(hsp/S-1)<=0.3 else 'FAIL'
out=dict(omega=omega,lambda_dB=lam,S_pred=S,I1_detect_fraction=detected/24,landings=lands,hist=h.tolist(),
 hist_peak_spacing=hsp,I2=I2,screen_peaks=pk.tolist(),screen_peak_spacing=sp,I3=I3,screen_profile=prof.tolist())
print(json.dumps({k:v for k,v in out.items() if k not in('screen_profile',)},indent=1)); json.dump(out,open('slits.json','w'),indent=1)
