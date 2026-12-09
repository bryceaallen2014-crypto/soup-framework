# NOT pre-registered: does grip appear when the strand is pressed hard into the bumps? finer load steps (1.01).
exec(open('grip.py').read().split('# commensurate spacing')[0])
import sys
res=[]
for Th in (1.0,30.0,100.0):
    X,u0,u1,mid=build(math.pi,0.79); P=post(-3,4); X=minimize(X,P,0.79,u0,u1,Th,Th,iters=2000)
    rs=float(torch.sqrt(X[mid,0]**2+X[mid,1]**2)); b=rs*dphi
    for th in (math.pi,2*math.pi,4*math.pi):
        r,rsl=slip_ratio(th,b,Th,step=1.01,kmax=50)
        res.append(dict(T_hold=Th,theta=th,ratio=r,rs=rsl,b=b)); print(Th,round(th,2),round(r,3),round(rsl,3),file=sys.stderr)
json.dump(res,open('grip_posthoc.json','w'),indent=1)
