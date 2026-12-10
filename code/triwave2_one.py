import sys, json
exec(open('triwave2_lib.py').read())
which,delta=sys.argv[1],sys.argv[2]
Wf=Pstar if which=='P' else BD
v=S(delta,Wf,13,fD2); json.dump({"which":which,"delta":delta,"S2":mp.nstr(v,25)},open(f"tw2_{which}_{delta}.json","w")); print(which,delta,mp.nstr(v,20),flush=True)
