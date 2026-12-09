import numpy as np, json
from qwalk2 import levels
wb=0.02; res={}; allok=True
for th,m in [(0.15,0.3112),(0.25,0.5475)]:
    E,vec,X,Y=levels(80,th,wb,m,k=14); E=E[E>2*th-0.5*wb]
    cl=[[E[0]]]
    for e in E[1:]:
        if e-cl[-1][-1]<=0.1*wb: cl[-1].append(e)
        else: cl.append([e])
    c=[np.mean(x) for x in cl]; deg=[len(x) for x in cl]
    Eg,vg=None,None
    # ground state vector = lowest E above threshold
    allE=E; 
    E2,vec2,X,Y=levels(80,th,wb,m,k=14); i=np.argmin(np.where(E2>2*th-0.5*wb,E2,9)); v=vec2[:,i].reshape(80,80,2); p=(np.abs(v)**2).sum(2); p/=p.sum()
    r2=float((p*(X**2+Y**2)).sum())
    Q1=abs((c[1]-c[0])/wb-1)<=0.05 and abs((c[2]-c[0])/(2*wb)-1)<=0.05
    Q2=deg[:3]==[1,2,3]; Q3=abs(r2*m*wb-1)<=0.10; Q4=abs((c[0]-2*th)/wb-1)<=0.10
    print('theta',th,'clusters',np.round((np.array(c[:4])-2*th)/wb,4),'(units of wb above 2theta)','deg',deg[:4],'<r^2> %.1f target %.1f'%(r2,1/(m*wb)))
    print('   Q1',Q1,'Q2',Q2,'Q3',Q3,'Q4',Q4); allok&=Q1 and Q2 and Q3 and Q4
    res[th]=dict(levels_over_wb=((np.array(c)-2*th)/wb).tolist(),deg=deg,r2=r2,Q=[Q1,Q2,Q3,Q4])
print('PASS',allok); json.dump(res,open('qwalk_results.json','w'),default=bool)
