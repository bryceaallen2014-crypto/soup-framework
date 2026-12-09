import sys; sys.argv=['x']
exec(open('flag2d.py').read().split("if __name__")[0])
mu=0.25; size=(1/mu)**0.25
q=run((0,-1,1),mu,N=128,L=14*size)
for sep in (0.0,1.0,2.5):
    a=run((-1,-1,2),mu,N=128,L=14*size,sep=sep*size)
    print('sep',sep,'adj',a,'ratio',a[0]/q[0],flush=True)
print('quark',q)
