# NOT pre-registered: are orphan charges fluctuating (annealed) or frozen? |<Q>| over orphan nodes; 0 = fluctuating, 1 = frozen.
exec(open('dilute.py').read().split('res={}')[0].replace("    return dict(f=f,","    globals()['_mq']=mq; globals()['_orph']=[n for n in live if len(nb_[n])%2==1]\n    return dict(f=f,"))
import sys
out={}
for f in (0.026,0.05):
    for seed in (0,1,2):
        r=run(f,sweeps=1200,burn=300,seed=seed)
        ab=float(np.mean(np.abs(_mq[_orph])))
        out[f'{f}_s{seed}']=dict(Qenc_3_5=r['Qenc_3_5'],orphan_mean_abs_charge=ab)
        print(f,seed,round(r['Qenc_3_5'],3),round(ab,3),file=sys.stderr,flush=True)
json.dump(out,open('dilute_posthoc.json','w'),indent=1)
