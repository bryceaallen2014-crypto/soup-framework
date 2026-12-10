"""v226: Koide for quark triplets with look-elsewhere control. See quarkkoide_predeclared.md"""
import numpy as np, itertools, json
P = dict(u=2.16e-3, d=4.70e-3, s=93.5e-3, c=1.2730, b=4.183, t=172.57)
Z = dict(u=1.23e-3, d=2.67e-3, s=53.16e-3, c=0.620, b=2.839, t=168.26)
L = dict(e=0.51099895e-3, mu=0.1056583755, tau=1.77686)
def Q(ms): ms = np.asarray(ms); return ms.sum()/np.sqrt(ms).sum()**2
out = {"leptons": Q(list(L.values()))}
for name, S in (("P", P), ("Z", Z)):
    trip = {"".join(k): Q([S[x] for x in k]) for k in itertools.combinations("udscbt", 3)}
    out[name] = dict(uct=trip["uct"], dsb=trip["dsb"], near=sorted([(k, round(v, 4)) for k, v in trip.items() if abs(v-2/3) < 0.01]),
                     all=dict(sorted(trip.items(), key=lambda kv: abs(kv[1]-2/3))))
out["K1_pass"] = any(abs(out["P"][k]-2/3) < 0.01 and abs(out["Z"][k]-2/3) < 0.01 for k in ("uct", "dsb"))
both = sorted(set(k for k, _ in out["P"]["near"]) & set(k for k, _ in out["Z"]["near"]))
out["near_in_both"] = both
rng = np.random.default_rng(226); N = 200000
lm = rng.uniform(np.log(1e-3), np.log(175), size=(N, 6)); m = np.exp(lm)
hit = np.zeros(N, bool)
for k in itertools.combinations(range(6), 3):
    mm = m[:, k]; q = mm.sum(1)/np.sqrt(mm).sum(1)**2; hit |= np.abs(q-2/3) < 0.01
out["p_any_of_20_within_0.01"] = float(hit.mean())
out["mixed_lead"] = bool(both and out["p_any_of_20_within_0.01"] < 0.05)
print(json.dumps({k: v for k, v in out.items() if k not in ("P", "Z")}, indent=1))
for n in ("P", "Z"): print(n, "uct %.4f dsb %.4f" % (out[n]["uct"], out[n]["dsb"]), "near:", out[n]["near"])
json.dump(out, open("quarkkoide.json", "w"), indent=1)
