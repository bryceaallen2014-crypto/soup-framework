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
res={}
# B1/B2
for turns,key in ((1,'B1'),(2,'B2')):
    x0,end=straight(turns); E0=energy(x0,end,0.).item()
    xs=x0.repeat(20,1,1)+0.05*torch.randn(20,N-1,4)
    xf=relax(xs,end,0.)
    Ef=energy(xf,end,0.).numpy(); res[key+'_E_start']=E0; res[key+'_E_final']=Ef.tolist()
floor=Kb*N*math.sin(math.pi/N)**2
res['floor']=floor
res['B1']='PASS' if min(res['B1_E_final'])>=0.9*floor else 'FAIL'
fr=np.mean(np.array(res['B2_E_final'])<0.01*res['B2_E_start']); res['B2_fraction_untied']=float(fr)
res['B2']='PASS' if fr>=0.5 else 'FAIL'
print('B',res['B1'],min(res['B1_E_final']),res['B2'],fr,file=sys.stderr)
# P1
x0,end=straight(1); kept={}
for F in (0,0.05,0.1,0.2,0.5,1,2):
    xs=x0.repeat(6,1,1)+0.02*torch.randn(6,N-1,4)
    xf=relax(xs,end,float(F),noise=0.01)
    E=energy(xf,end,float(F)); i=int(E.argmin()); kept[F]=float(twist(xf[i:i+1],end))
res['P1_twist_kept']=kept
res['P1']='PASS' if kept[0]<=0.6 and kept[2]>=0.9 else 'FAIL'
print('P1',kept,file=sys.stderr)
# P2: untying trajectory at F=0 from a 4pi start
x0,end=straight(2)
for seed in range(10):
    torch.manual_seed(100+seed)
    xs=x0+0.05*torch.randn(1,N-1,4)
    xf,traj=relax(xs,end,0.,record=True)
    if energy(xf,end,0.).item()<0.01*energy(x0,end,0.).item(): break
traj=torch.cat(traj+[xf])
d=torch.cat([torch.zeros(1),(traj[1:]-traj[:-1]).flatten(1).norm(dim=1)]).cumsum(0)
K=24; pick=[int(torch.searchsorted(d,v)) for v in torch.linspace(0,d[-1],K)]; pick[-1]=len(traj)-1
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
    tw0=float(twist(p[0:1],end)); stable=abs(tw0-2)<0.15
    P2[F]=dict(barrier=float(E.max()-E[0]),start_twist=tw0,straight_stable=bool(stable),E_profile=E.tolist())
    print('F',F,P2[F]['barrier'],tw0,file=sys.stderr)
res['P2']=P2
st=[F for F in P2 if P2[F]['straight_stable']]
bars=[P2[F]['barrier'] for F in st]
res['P2_stable_F']=st
res['P2_verdict']='PASS' if len(bars)>=2 and all(b2>b1 for b1,b2 in zip(bars,bars[1:])) else 'FAIL'
need=7.3*Kt
okF=[F for F in st if F<=Kt and P2[F]['barrier']>=need]
res['P3_needed_barrier']=need
res['P3_barrier_over_Kt']={F:P2[F]['barrier']/Kt for F in st}
res['P3_exponent_at_F']={F:P2[F]['barrier']/Kt*20.46 for F in st}
res['P3']='PASS' if okF else 'FAIL'
print(json.dumps({k:v for k,v in res.items() if k not in('P2','B1_E_final','B2_E_final')},indent=1))
json.dump(res,open('belt.json','w'),indent=1)
