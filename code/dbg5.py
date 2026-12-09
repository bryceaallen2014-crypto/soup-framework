exec(open('stage3.py').read().split("rows={}")[0])
src=open('stage3.py').read()
body=src[src.index("def model(KU,grain):"):src.index("def eta(")]
body=body.replace("    def solve(gf,mask,need_barrier=True):","    def solve(gf,mask,need_barrier=True,win=(70,130)):").replace("np.arange(70,130)[np.argsort(-d[70:130])[:8]]","np.arange(*win)[np.argsort(-d[win[0]:win[1]])[:8]]")
body=body.replace("    gper=0.1995/grain; cl=1.0/grain; full_mask=np.ones_like(D,bool)","    return solve,mk,relax,one,E_nf\n    gper=0")
exec(body)
solve,mk,relax,one,Enf=model(20.46,2.0)
gf=0.09975*0.16386; mask=(D<=24)
a_link,a_site,E,grad,parts,full=mk(); xs=one.copy()
for it in range(8):
    xs,E0=relax(E,grad,full,xs); el,es,d=parts(xs); e=el+0.5*(es[:-1]+es[1:])
    Phi=-gf*((e[None,:]/Dm)*mask).sum(1); a_link[:]=np.minimum(3.0,1-2*Phi); a_site[:]=np.concatenate([[a_link[0]],0.5*(a_link[:-1]+a_link[1:]),[a_link[-1]]])
xs,E0=relax(E,grad,full,xs); _,_,d=parts(xs)
print('E0',E0,'a range',a_link.min(),a_link.max())
for j in range(60,141,4):
    xx=xs.copy(); Emax=-1e9; jumps=0; prev=xx.copy(); Es=[]
    for ph in np.linspace(d[j],np.pi,25):
        xx,Ej=relax(E,grad,full,xx,fix=(j,ph)); Emax=max(Emax,Ej); Es.append(Ej)
        jumps=max(jumps,np.abs(xx-prev).max()); prev=xx.copy()
    print(j,round(d[j],3),'a',round(a_link[j],2),'barrier',round(Emax-E0,3),'maxjump',round(jumps,2),'Eend-E0',round(Es[-1]-E0,2))
