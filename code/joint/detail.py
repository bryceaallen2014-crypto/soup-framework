import sys, json, glob, warnings; warnings.filterwarnings('ignore')
import joint as J
cat = sys.argv[1]; J.set_catalogue(cat); out = {}
for kind in ['lcdm', 'pipe', 'flag']:
    fs = glob.glob(f'log2_{kind}_{cat}_*.txt')
    if cat == 'pantheon+': fs = [f'log2_{kind}_pantheon+_' + ('flagA' if kind == 'flag' else kind) + '.txt']
    if not fs: continue
    l = open(fs[0]).read().strip().split('\n')[-1]; c, x = l.split(' ', 1); x = json.loads(x)
    tot, info = J.evaluate(kind, x, detail=True)
    g = info['growth']; out[kind] = dict(chi2=tot, x=x, S8=g['S8'], sigma8=g['sigma8'], Om=g['Om_true'], fs8=g['fs8'], parts=info['parts'],
        **{k: info[k] for k in ['peak', 'zpeak', 'de_z2', 'dm_change_pct'] if k in info})
json.dump(out, open(f'det_{cat}.json', 'w'), indent=1, default=float)
for k, v in out.items(): print(cat, k, round(v['chi2'], 2), 'S8 %.3f' % v['S8'], {q: round(v[q], 3) for q in ['peak', 'zpeak', 'de_z2', 'dm_change_pct'] if q in v})
