import numpy as np, json
from multiprocessing import Pool
from screen import run
def loop_measure(psi,Ax,Ay,f,N=96,h=16,dx=0.5):
    c=N//2; i0,i1=c-h,c+h   # square loop through sites i0..i1 around centre (centre between cells c-1,c)
    path=[(i,i0) for i in range(i0,i1)]+[(i1,j) for j in range(i0,i1)]+[(i,i1) for i in range(i1,i0,-1)]+[(i0,j) for j in range(i1,i0,-1)]
    ph=np.angle(psi); w=0.0
    for k in range(len(path)):
        a=path[k]; b=path[(k+1)%len(path)]; w+=np.angle(np.exp(1j*(ph[b]-ph[a])))
    n=int(np.rint(w/(2*np.pi)))
    flux_dyn=0.0
    for i in range(i0,i1):
        for j in range(i0,i1):
            flux_dyn+=(Ax[i,j]+Ay[i+1,j]-Ax[i,j+1]-Ay[i,j])*dx
    return n, flux_dyn/(2*np.pi)+f
def job(f):
    _,(psi,Ax,Ay)=run(fext=f,B0=0.0,tauQ=400,noise=1e-4,seed=0); n,phi=loop_measure(psi,Ax,Ay,f); return f,n,phi,float(np.abs(psi).mean())
if __name__=="__main__":
    with Pool(2) as p: R=p.map(job,[0.3,0.7,1.3,2.6])
    P1=all(n==int(np.floor(f+0.5)) for f,n,_,_ in R); P2=all(abs(phi-n)<=0.15 for f,n,phi,_ in R)
    for r in R: print('intruder f=%.1f -> kept whole knots n=%d (round=%d), total flux inside %.3f quanta, mean|psi| %.3f'%(r[0],r[1],int(np.floor(r[0]+0.5)),r[2],r[3]))
    print('P1',P1,'P2',P2,'PASS',P1 and P2); json.dump(dict(runs=R,P=[bool(P1),bool(P2)]),open('screen_results.json','w'))
