"""v291 (see colourledger_predeclared.md): colour-horizon ledger with cells c/sigma - paper numbers."""
import numpy as np, json
out = {}
for sig in (0.16, 0.19, 0.22):                       # sigma independence check, GeV^2
    T = np.sqrt(sig / (2 * np.pi)); a = 2 * np.pi * T; R = 1 / a
    for c in (0.5, 1.0, 2.0):
        out.setdefault('L1_N', {})[f'sigma{sig}_c{c}'] = float(4 * np.pi * R**2 / (c / sig))
out['L1_N_formula'] = '2/c'; out['L1_A1'] = 'FAIL: no rule fixes c (gravity uses 1/4G; colour horizon has no entropy-per-area law)'
out['L2'] = dict(T_MeV=1000 * np.sqrt(0.19 / (2 * np.pi)), A2='FAIL (same as borrowed C4)')
# L3: information in one light q-qbar flavour choice with strangeness suppression gamma_s ~ 0.3 (u:d:s = 1:1:0.3)
p = np.array([1, 1, 0.3]); p = p / p.sum(); H = float(-(p * np.log(p)).sum())
out['L3'] = dict(cap_nats_c1=2 * np.log(3), flavour_choice_nats=H, flavour_spin_nats=H + np.log(4), A2='FAIL: cap not binding for c ~ 1; binding only if c chosen (A1)')
out['L4'] = dict(A2='FAIL: total entropy not capped (number of breaks grows with energy)')
out['verdict'] = 'REJECT - no candidate passes A1-A3; colour-horizon ledger not adopted; C4 stays interpretation'
print(json.dumps(out, indent=1)); json.dump(out, open('colourledger.json', 'w'), indent=1)
