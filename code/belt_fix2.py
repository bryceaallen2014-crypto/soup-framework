# Disclosed post-result fix, part 2: same long relaxation for one unit (fair check), then P2/P3 with a real untying path.
import torch, numpy as np, json, math, sys
torch.set_default_dtype(torch.float64); torch.manual_seed(2)
N=30; Kb=1.0; Kt=3.0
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
x0,end1=straight(1); torch.manual_seed(8)
x=x0.repeat(8,1,1)+0.05*torch.randn(8,N-1,4)
for stage in range(8): x=relax(x,end1,0.,steps=6000,noise=0.03 if stage==0 else 0.0)
B1long=energy(x,end1,0.).numpy().tolist(); print('B1 long',B1long,file=sys.stderr)
x0,end=straight(2); torch.manual_seed(7)
xs=x0+0.05*torch.randn(1,N-1,4); traj=[]
for stage in range(6):
    xs,tr=relax(xs,end,0.,steps=6000,noise=0.03 if stage==0 else 0.0,record=True); traj+=tr
xf=xs; print('end E',energy(xf,end,0.).item(),file=sys.stderr)
traj=torch.cat(traj+[xf])
d=torch.cat([torch.zeros(1),(traj[1:]-traj[:-1]).flatten(1).norm(dim=1)]).cumsum(0)
K=24; pick=[min(int(torch.searchsorted(d,v)),len(traj)-1) for v in torch.linspace(0,d[-1],K)]; pick[-1]=len(traj)-1
path0=traj[pick].clone()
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

P2={}
for F in (0.5,1,2,3,4):
    p,E=neb(path0,float(F))
    tw0=float(twist(p[0:1],end))
    P2[F]=dict(barrier=float(E.max()-E[0]),start_twist=tw0,end_twist=float(twist(p[-1:],end)),straight_stable=bool(abs(tw0-2)<0.15),peak=int(E.argmax()),E_profile=E.tolist())
    print('F',F,P2[F]['barrier'],tw0,P2[F]['end_twist'],P2[F]['peak'],file=sys.stderr)
res={'B1_long_E':B1long,'floor':Kb*N*math.sin(math.pi/N)**2,'P2':P2}
st=[F for F in P2 if P2[F]['straight_stable']]; bars=[P2[F]['barrier'] for F in st]
res['P2_verdict']='PASS' if len(bars)>=2 and all(b2>b1 for b1,b2 in zip(bars,bars[1:])) else 'FAIL'
res['P3_barrier_over_Kt']={F:P2[F]['barrier']/Kt for F in st}
res['P3_exponent']={F:P2[F]['barrier']/Kt*20.46 for F in st}
res['P3']='PASS' if any(F<=Kt and P2[F]['barrier']>=7.3*Kt for F in st) else 'FAIL'
print(json.dumps({k:v for k,v in res.items() if k!='P2'},indent=1)); json.dump(res,open('belt_fix2.json','w'),indent=1)
