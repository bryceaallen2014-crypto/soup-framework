"""v216: early-universe quiet test for the grain-noise dark energy. See early_predeclared.md"""
import numpy as np, json, sys, time
import types
cosmo = types.SimpleNamespace(NEFF=3.046, Model=object)   # ever.py needs only NEFF; avoid cosmo.py's data loading
sys.modules['cosmo'] = cosmo
from ever import history, X

WB, WC = 0.0224, 0.120
WR = 2.469e-5*(1+0.2271*cosmo.NEFF); WM = WB+WC+0.000645
a = np.exp(X)
i_rec = int(np.argmin(np.abs(a - 1/1091)))
i_z05 = int(np.argmin(np.abs(a - 1/1.5)))

def omega_de(lam):
    return lam/(WR/a**4 + WM/a**3 + lam)

def run(alpha, n, seed):
    rng = np.random.default_rng(seed)
    rows = []
    for k in range(n):
        r = history(alpha, WB, WC, rng.normal(size=X.size))
        if r is None:
            rows.append(None); continue
        _, lam, h = r
        od = omega_de(lam)
        rows.append(dict(h=float(h), early=float(od[0]), rec=float(od[i_rec]), today=float(od[-1]),
                         rho_falls=bool(lam[-1] < lam[i_z05])))
    valid = [r for r in rows if r]
    quiet = [r for r in valid if abs(r["early"]) < 0.06 and abs(r["rec"]) < 0.06]
    e3 = [r for r in quiet if 0.6 <= r["today"] <= 0.8]
    return dict(alpha=alpha, n=n, valid=len(valid),
                frac_quiet=len(quiet)/max(len(valid), 1),
                rms_early=float(np.sqrt(np.mean([r["early"]**2 for r in valid]))),
                rms_rec=float(np.sqrt(np.mean([r["rec"]**2 for r in valid]))),
                rms_today=float(np.sqrt(np.mean([r["today"]**2 for r in valid]))),
                median_abs_rec=float(np.median([abs(r["rec"]) for r in valid])),
                e3_n=len(e3), e3_frac_falling=(sum(r["rho_falls"] for r in e3)/len(e3)) if e3 else None)

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    t = time.time()
    out = {"alpha1": run(1.0, n, 216), "alpha072": run(0.72, n, 2160)}
    # E2: Brownian bridge with fraction f of the budget used: Var ratio = 1 - N/N_tot <= 1; early N << N_today, so f_early ~ 0
    f_today = 1/13
    out["E2"] = dict(f_today=f_today, rms_factor_today=float(np.sqrt(1-f_today)), rms_factor_early=1.0)
    out["seconds"] = time.time()-t
    print(json.dumps(out, indent=1)); json.dump(out, open("early.json", "w"), indent=1)
