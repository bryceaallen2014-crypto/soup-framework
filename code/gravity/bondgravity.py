import numpy as np, json
def gf2rank(M):
    M=M.copy()%2; M=M.astype(np.uint8); r=0; rows,cols=M.shape
    for c in range(cols):
        piv=np.nonzero(M[r:,c])[0]
        if len(piv)==0: continue
        p=r+piv[0]; M[[r,p]]=M[[p,r]]
        nz=np.nonzero(M[:,c])[0]; nz=nz[nz!=r]; M[nz]^=M[r]
        r+=1
        if r==rows: break
    return r
def build(L):
    N=L*L; nb=3*N; s=lambda i,j:(i%L)*L+(j%L); b=lambda i,j,t:3*s(i,j)+t
    pos=np.array([[i+0.5*j,j*np.sqrt(3)/2] for i in range(L) for j in range(L)])
    ends=np.zeros((nb,2),int)
    for i in range(L):
        for j in range(L):
            ends[b(i,j,0)]=[s(i,j),s(i+1,j)]; ends[b(i,j,1)]=[s(i,j),s(i,j+1)]; ends[b(i,j,2)]=[s(i,j),s(i-1,j+1)]
    stars=np.zeros((N,nb),np.uint8)
    for i in range(L):
        for j in range(L):
            for (a,c,t) in ((i,j,0),(i-1,j,0),(i,j,1),(i,j-1,1),(i,j,2),(i+1,j-1,2)): stars[s(i,j),b(a,c,t)]=1
    tris=[]
    for i in range(L):
        for j in range(L):
            up=np.zeros(nb,np.uint8); up[[b(i,j,0),b(i,j,1),b(i+1,j,2)]]=1
            dn=np.zeros(nb,np.uint8); dn[[b(i+1,j,1),b(i,j+1,0),b(i+1,j,2)]]=1
            tris+= [up,dn]
    tris=np.array(tris)
    h1=np.zeros(nb,np.uint8); h1[[b(i,0,0) for i in range(L)]]=1
    h2=np.zeros(nb,np.uint8); h2[[b(0,j,1) for j in range(L)]]=1
    return N,nb,pos,ends,stars,tris,h1,h2
# sanity: each star should commute with each triangle (even overlap)
out={}
for L in (3,4,6):
    N,nb,pos,ends,stars,tris,h1,h2=build(L)
    comm=int(((stars.astype(int)@tris.T.astype(int))%2).sum())
    rs=gf2rank(stars); rf=gf2rank(tris)
    phys=nb-rs   # gauge orbits
    out[f'L{L}']=dict(N=N,bonds=nb,gauge_rank=rs,flux_rank=rf,physical_bits=phys,predicted=2*N+1,
                      flux_plus_holonomy=rf+2,anticommuting_pairs=comm)
G1=all(v['physical_bits']==v['predicted'] and v['flux_plus_holonomy']==v['predicted'] and v['anticommuting_pairs']==0 for v in out.values())
print(json.dumps(out,indent=1)); json.dump(dict(G1=out,G1_result='PASS' if G1 else 'FAIL'),open('bondgravity_G1.json','w'),indent=1)
