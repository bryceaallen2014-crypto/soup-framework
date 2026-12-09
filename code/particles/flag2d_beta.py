import sys; sys.argv=['x']
exec(open('flag2d.py').read().split("if __name__")[0])
import json
out=[]
for beta in (0.2,2.0):
    mu=beta**2; size=(1/mu)**0.25
    q=run((0,-1,1),mu,N=96,L=12*size); a=run((-1,-1,2),mu,N=96,L=12*size,sep=1.5*size); s=run((0,-2,2),mu,N=96,L=12*size)
    out.append(dict(beta=beta,quark=q,adj=a,sext=s,r_adj=a[0]/q[0],r_sext=s[0]/q[0])); print(out[-1],flush=True)
json.dump(out,open('flag2d_beta.json','w'),indent=1)
