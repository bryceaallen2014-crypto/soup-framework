import torch, numpy as np, json, math, sys
torch.set_default_dtype(torch.float64); torch.manual_seed(2)
N=30; Kt=3.0; Kb=Kt/float(__import__("sys").argv[1])
def qmul(a,b):
    w1,x1,y1,z1=a.unbind(-1); w2,x2,y2,z2=b.unbind(-1)
    return torch.stack([w1*w2-x1*x2-y1*y2-z1*z2, w1*x2+x1*w2+y1*z2-z1*y2, w1*y2-x1*z2+y1*w2+z1*x2, w1*z2+x1*y2-y1*x2+z1*w2],-1)
def conj(a): return a*torch.tensor([1.,-1,-1,-1])
def zrot(th): return torch.tensor([math.cos(th/2),0,0,math.sin(th/2)])
def frames(x,end):           # x: (B,N-1,4) free frames
    B=x.shape[0]; x=x/x.norm(dim=-1,keepdim=True)
    f0=torch.tensor([1.,0,0,0]).expand(B,1,4); fN=end.expand(B,1,4)
    return torch.cat([f0,x,fN],1)
def parts(x,end):
    f=frames(x,end); r=qmul(conj(f[:,:-1]),f[:,1:])
    return f,r
def energy(x,end,F):
    f,r=parts(x,end)
    e=(Kb*(r[...,1]**2+r[...,2]**2)+Kt*r[...,3]**2).sum(1)
    w,a,b,c=f.unbind(-1); tz=1-2*(a**2+b**2)
    return e-F*tz.sum(1)
def twist(x,end):
    f,r=parts(x,end); s=torch.sign(r[...,0]); s[s==0]=1
    return (2*torch.atan2(r[...,3]*s,r[...,0]*s)).sum(1)/(2*math.pi)
def straight(turns):
    th=[2*math.pi*turns*i/N for i in range(N+1)]
    q=torch.stack([zrot(t) for t in th]); return q[1:-1].unsqueeze(0),q[-1]
def relax(x,end,F,steps=6000,lr=0.01,noise=0.03,record=False):
    x=x.clone().requires_grad_(True); traj=[]
    for t in range(steps):
        E=energy(x,end,F).sum(); g,=torch.autograd.grad(E,x)
        with torch.no_grad():
            sig=noise*max(0.0,1-t/(0.6*steps))
            x-= lr*g; x+= sig*math.sqrt(lr)*torch.randn_like(x); x/=x.norm(dim=-1,keepdim=True)
        if record and t%20==0: traj.append(x.detach().clone())
    return (x.detach(),traj) if record else x.detach()

import sys
def path_for():
    x0,end=straight(2); torch.manual_seed(7)
    xs=x0+0.05*torch.randn(1,N-1,4); traj=[]
    for stage in range(6):
        xs,tr=relax(xs,end,0.,steps=6000,noise=0.03 if stage==0 else 0.0,record=True); traj+=tr
    Ef=energy(xs,end,0.).item()
    traj=torch.cat(traj+[xs])
    d=torch.cat([torch.zeros(1),(traj[1:]-traj[:-1]).flatten(1).norm(dim=1)]).cumsum(0)
    pick=[min(int(torch.searchsorted(d,v)),len(traj)-1) for v in torch.linspace(0,d[-1],24)]; pick[-1]=len(traj)-1
    return traj[pick].clone(),end,Ef
def neb(path,F,iters=8000,dt=0.004,ks=5.0):
    p=path.clone()
    # relax endpoints at this F without noise
    for j in (0,-1):
        p[j:j+1]=relax(p[j:j+1] if j==0 else p[j:],end,F,steps=3000,noise=0.0)
    for it in range(iters):
        q=p.clone().requires_grad_(True); E=energy(q,end,F); g,=torch.autograd.grad(E.sum(),q)
        with torch.no_grad():
            tau=(p[2:]-p[:-2]); tau/=tau.flatten(1).norm(dim=1).view(-1,1,1)
            gi=g[1:-1]; gpar=(gi*tau).flatten(1).sum(1).view(-1,1,1)
            dn=(p[2:]-p[1:-1]).flatten(1).norm(dim=1); dp=(p[1:-1]-p[:-2]).flatten(1).norm(dim=1)
            force=-(gi-gpar*tau)+ks*(dn-dp).view(-1,1,1)*tau
            if it>iters//3:
                c=int(E[1:-1].argmax()); force[c]=-gi[c]+2*gpar[c]*tau[c]
            p[1:-1]+=dt*force; p/=p.norm(dim=-1,keepdim=True)
    E=energy(p,end,F).detach()
    return p,E

ratio=float(sys.argv[1]); Kt=3.0; Kb=Kt/ratio
path0,end,Ef=path_for()
p,E=neb(path0,3.0)
out=dict(Kt_over_Kb=ratio,Kb=Kb,untied_E_at_F0=Ef,barrier=float(E.max()-E[0]),barrier_over_Kt=float(E.max()-E[0])/Kt,
 start_twist=float(twist(p[0:1],end)),end_twist=float(twist(p[-1:],end)))
print(json.dumps(out))
