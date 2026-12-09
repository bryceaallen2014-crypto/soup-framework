import numpy as np, json, time
from scipy.spatial import cKDTree
rng=np.random.default_rng(7); N=10000
prog=open('jam2_progress.txt','w')
def P(m): prog.write(m+'\n'); prog.flush()
def fire(u,L,maxit=20000):
    # u: positions in units of diameter, box L; returns u, U/N
    v=np.zeros_like(u); dt=0.05; a=0.1; npos=0
    def forces(u,pr):
        w=u[pr[:,0]]-u[pr[:,1]]; w-=np.round(w/L)*L; r=np.linalg.norm(w,axis=1)
        m=r<1; pr2=pr[m]; w=w[m]; r=r[m]; ov=1-r
        f=(ov/r)[:,None]*w; F=np.zeros_like(u); np.add.at(F,pr2[:,0],f); np.add.at(F,pr2[:,1],-f)
        return F,0.5*np.sum(ov**2)
    pr=None
    for it in range(maxit):
        if it%10==0: pr=cKDTree(u%L,boxsize=L).query_pairs(1.3,output_type='ndarray')
        F,U=forces(u,pr)
        if U/N<1e-16 or np.abs(F).max()<1e-12: break
        Pw=np.sum(F*v)
        v=(1-a)*v+a*np.linalg.norm(v)*F/(np.linalg.norm(F)+1e-300)
        if Pw>0:
            npos+=1
            if npos>5: dt=min(dt*1.1,0.5); a*=0.99
        else: npos=0; dt*=0.5; v[:]=0; a=0.1
        v+=F*dt; u=u+v*dt
    return u%L,U/N,it
phi=0.70; L=np.sqrt(np.pi*N/(4*phi)); u=rng.random((N,2))*L
u,U,it=fire(u,L); P(f'start phi {phi} U/N {U:.1e} it {it}')
lo,hi=0.70,None; step=0.02; t0=time.time()
while True:
    newphi=lo+step if hi is None else 0.5*(lo+hi)
    Ln=np.sqrt(np.pi*N/(4*newphi)); un=u*(Ln/L)
    un,U,it=fire(un,Ln)
    jammed=U/N>1e-14
    P(f'phi {newphi:.5f} U/N {U:.2e} it {it} jammed {jammed} t {time.time()-t0:.0f}s')
    if jammed: hi=newphi; uj,Lj=un,Ln
    else: lo=newphi; u,L=un,Ln
    if hi is not None and hi-lo<2e-4: break
    if hi is None and newphi>0.80: step=0.005
np.save('jam2_x.npy',uj); json.dump(dict(phi_lo=lo,phi_J=hi,L=Lj),open('jam2.json','w')); P('DONE')
