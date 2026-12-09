exec(open('dbg5.py').read().split("gf=0.09975*0.16386")[0])
for label,gf in (('no fold',0.0),('full fold at s_set',0.09975*0.16386)):
    mask=np.ones_like(D,bool)
    a_link,a_site,E,grad,parts,full=mk(); xs=one.copy()
    for it in range(8 if gf>0 else 1):
        xs,E0=relax(E,grad,full,xs); el,es,d=parts(xs); e=el+0.5*(es[:-1]+es[1:])
        if gf>0:
            Phi=-gf*((e[None,:]/Dm)*mask).sum(1); a_link[:]=np.minimum(3.0,1-2*Phi); a_site[:]=np.concatenate([[a_link[0]],0.5*(a_link[:-1]+a_link[1:]),[a_link[-1]]])
    xs,E0=relax(E,grad,full,xs); _,_,d=parts(xs)
    k=np.argsort(-d)[:6]
    print(label,'E0',round(E0,2),'kink-core links',sorted(k.tolist()),'max d',round(d.max(),3))
    best=1e9
    for j in k:
        xx=xs.copy(); Emax=-1e9; jumps=0; prev=xx.copy()
        for ph in np.linspace(d[j],np.pi,61):
            xx,Ej=relax(E,grad,full,xx,fix=(int(j),ph)); Emax=max(Emax,Ej); jumps=max(jumps,np.abs(xx-prev).max()); prev=xx.copy()
        print('  link',j,'barrier',round(Emax-E0,3),'maxjump',round(jumps,3)); best=min(best,Emax-E0)
    print('  best',best)
