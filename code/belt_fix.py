# Disclosed post-result fix: B2 relaxations were too short (6000 steps); P2 therefore had no untying path.
exec(open('belt.py').read().split('res={}')[0])
import sys
x0,end=straight(2); E0=energy(x0,end,0.).item()
torch.manual_seed(7)
xs=x0.repeat(8,1,1)+0.05*torch.randn(8,N-1,4)
out=[]
x=xs
for stage in range(8):
    x=relax(x,end,0.,steps=6000,noise=0.03 if stage==0 else 0.0)
    out.append(energy(x,end,0.).numpy().round(4).tolist()); print(stage,out[-1],file=sys.stderr)
json.dump(dict(E0=E0,stages=out),open('belt_fix_B2.json','w'))
