# post-hoc control (not pre-registered): is kappa~1 special to the honeycomb, or generic to any grid?
import numpy as np, json
rng=np.random.default_rng(7); s3=np.sqrt(3)
def stE(p):
    a=np.linalg.norm(p[0]-p[1]);b=np.linalg.norm(p[1]-p[2]);c=np.linalg.norm(p[0]-p[2]);u=p[1]-p[0];v=p[2]-p[0]
    return np.sqrt((a*a+b*b+c*c)/2+2*s3*abs(u[0]*v[1]-u[1]*v[0])/2)
def ok(p):
    for k in range(3):
        u=p[(k+1)%3]-p[k]; v=p[(k+2)%3]-p[k]
        if np.dot(u,v)/np.linalg.norm(u)/np.linalg.norm(v)<np.cos(np.radians(119)): return False
    return True
dp=[];dy=[]
for _ in range(20000):
    th=rng.uniform(0,2*np.pi);R=rng.uniform(20,60); dp.append((abs(np.cos(th))+abs(np.sin(th))))
    while True:
        p=rng.uniform(-1,1,(3,2))*rng.uniform(12,35)
        if ok(p): break
    rot=rng.uniform(0,2*np.pi); Rm=np.array([[np.cos(rot),-np.sin(rot)],[np.sin(rot),np.cos(rot)]]); q=p@Rm.T
    dy.append((np.ptp(q[:,0])+np.ptp(q[:,1]))/stE(q))
out={'square_grid_kappa':np.mean(dy)/np.mean(dp),'square_pair_detour':np.mean(dp),'square_Y_detour':np.mean(dy)}
print(out); json.dump(out,open('gapnet_control.json','w'),indent=1)
