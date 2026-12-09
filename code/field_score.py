import numpy as np, json
from multiprocessing import Pool
from field import run
R0s=[2,3,4,5,6,7,8,9,10]
def job(R0):
    out,_=run(0.05,float(R0),T=4000); t,R=out[:,0],out[:,5]
    Rend=float(R[t>=3500].mean()); a=R[t<=1000]; b=R[t>=3000]
    d1=abs(a[-1]-a[0])/1000; d2=abs(b[-1]-b[0])/1000
    return R0,Rend,d1,d2,R[::20].round(3).tolist()
if __name__=="__main__":
    with Pool(2) as p: res=p.map(job,R0s)
    cats=[]
    for R0,Re,d1,d2,_ in res:
        c='collapse' if Re<0.5 else 'escape' if Re>20 else 'frozen' if abs(Re-R0)<0.3 else 'drifted'
        cats.append(c); print(R0,'R_end %.3f'%Re,'drift first %.2e last %.2e'%(d1,d2),c)
    Re=np.array([r[1] for r in res]); 
    S1=any(sum(abs(Re-x)<=0.3 for x in Re)>=7 and x>0.5 for x in Re)
    cl=[];used=set()
    for i in np.argsort(Re):
        if i in used: continue
        m=[j for j in range(len(Re)) if abs(Re[j]-Re[i])<=0.3 and j not in used]
        if len(m)>=2: cl.append(float(Re[m].mean())); used|=set(m)
    sep=all(np.diff(sorted(cl))>=0.5) if len(cl)>=2 else False
    slowed=all(r[3]<0.2*r[2] for r,c in zip(res,cats) if c=='drifted')
    S2=len(cl)>=2 and sep and slowed
    S3=S2 and all(abs(d-20)/20<=0.25 for d in np.diff(np.array(sorted(cl))**2))
    print('clusters',np.round(cl,3),'S1',S1,'S2',S2,'S3',S3)
    json.dump(dict(runs=res,cats=cats,clusters=cl,S1=bool(S1),S2=bool(S2),S3=bool(S3)),open('field_results.json','w'))
