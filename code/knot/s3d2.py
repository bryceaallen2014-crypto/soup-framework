# v180 (S3D variant 2): resolved-size knot; args: U tag target ngrid
"""v179: Hopfion with the soup's stiffness, light (Faddeev-Skyrme) and gap on a grain lattice."""
TARGET=float(__import__("sys").argv[3]); NGRID=int(__import__("sys").argv[4])
import sys, json, math, numpy as np, torch
torch.set_default_dtype(torch.float64); torch.set_num_threads(4)
Uval=float(sys.argv[1]); tag=sys.argv[2]
K=20.46; c2=K/2; c4=c2*(TARGET/1.40)**2; N=NGRID; h=1.0; L=(N-1)/2
ax=torch.arange(N)-L; X,Y,Z=torch.meshgrid(ax,ax,ax,indexing='ij'); R=torch.sqrt(X**2+Y**2+Z**2)+1e-12
s=5.2*1.6/1.40/1.6  # profile scale ~5.2
f=math.pi*torch.exp(-(R/(TARGET*1.15))**2)
z0r,z0i=X/R*torch.sin(f),Y/R*torch.sin(f); z1r,z1i=torch.cos(f),Z/R*torch.sin(f)
n1=2*(z0r*z1r+z0i*z1i); n2=2*(z0i*z1r-z0r*z1i); n3=z1r**2+z1i**2-z0r**2-z0i**2
v=torch.stack([n1,n2,n3]).clone().requires_grad_(True)
edge=torch.zeros(N,N,N,dtype=torch.bool); edge[[0,-1],:,:]=True; edge[:,[0,-1],:]=True; edge[:,:,[0,-1]]=True
vac=torch.tensor([0.,0.,1.]).view(3,1,1,1)
def field(v): n=v/v.norm(dim=0,keepdim=True); return torch.where(edge,vac.expand_as(n),n)
def parts(v):
    n=field(v)
    c=n[:,1:-1,1:-1,1:-1]
    dx=(n[:,2:,1:-1,1:-1]-n[:,:-2,1:-1,1:-1])/2; dy=(n[:,1:-1,2:,1:-1]-n[:,1:-1,:-2,1:-1])/2; dz=(n[:,1:-1,1:-1,2:]-n[:,1:-1,1:-1,:-2])/2
    fc=n[:,:-1,:-1,:-1]; fx=n[:,1:,:-1,:-1]-fc; fy=n[:,:-1,1:,:-1]-fc; fz=n[:,:-1,:-1,1:]-fc
    cr=lambda a,b: torch.cross(a,b,dim=0)
    E2=c2*(fx**2+fy**2+fz**2).sum()
    e4=(cr(dx,dy)**2).sum(0)+(cr(dy,dz)**2).sum(0)+(cr(dz,dx)**2).sum(0); E4=c4*e4.sum()
    E0=Uval*(1-n[2]).sum()
    return E2,E4,E0,(c,dx,dy,dz,e4)
def diag(v):
    with torch.no_grad():
        E2,E4,E0,(c,dx,dy,dz,e4)=parts(v)
        dot3=lambda a,b:(a*b).sum(0)
        Bx,By,Bz=dot3(c,torch.cross(dy,dz,dim=0)),dot3(c,torch.cross(dz,dx,dim=0)),dot3(c,torch.cross(dx,dy,dim=0))
        M=Bx.shape[0]; k=torch.sin(torch.fft.fftfreq(M,d=1.0)*2*math.pi)
        KX,KY,KZ=torch.meshgrid(k,k,k,indexing='ij'); K2=KX**2+KY**2+KZ**2; K2[K2<1e-12]=1
        bx,by,bz=torch.fft.fftn(Bx),torch.fft.fftn(By),torch.fft.fftn(Bz)
        Ax=torch.fft.ifftn(1j*(KY*bz-KZ*by)/K2).real; Ay=torch.fft.ifftn(1j*(KZ*bx-KX*bz)/K2).real; Az=torch.fft.ifftn(1j*(KX*by-KY*bx)/K2).real
        Q=float((Ax*Bx+Ay*By+Az*Bz).sum()/(16*math.pi**2))
        n=field(v); dens=c2*((dx**2+dy**2+dz**2).sum(0))+c4*e4+Uval*(1-n[2,1:-1,1:-1,1:-1])
        Xi,Yi,Zi=X[1:-1,1:-1,1:-1],Y[1:-1,1:-1,1:-1],Z[1:-1,1:-1,1:-1]; w=dens/dens.sum()
        rms=float(torch.sqrt((w*(Xi**2+Yi**2+Zi**2)).sum()))
        E=float(E2+E4+E0); return dict(E=E,E2=float(E2),E4=float(E4),E0=float(E0),Q=Q,rms=rms,derrick=float((E2-E4+3*E0)/E))
opt=torch.optim.Adam([v],lr=0.005)
log=[diag(v)]; print(json.dumps(log[-1]),flush=True)
for it in range(1,8001):
    opt.zero_grad(); E2,E4,E0,_=parts(v); e=E2+E4+E0; e.backward(); opt.step()
    with torch.no_grad(): v.div_(v.norm(dim=0,keepdim=True))
    if it%250==0:
        d=diag(v); d['step']=it; log.append(d); print(json.dumps({k:(round(x,4) if isinstance(x,float) else x) for k,x in d.items()}),flush=True); json.dump(dict(log=log),open(f"s3d2_{tag}_partial.json","w"))
        if len(log)>4 and abs(log[-1]['E']-log[-2]['E'])<2e-6*abs(log[-1]['E']): break
json.dump(dict(U=Uval,c2=c2,c4=c4,log=log,final=log[-1]),open(f's3d2_{tag}.json','w'),indent=1)
