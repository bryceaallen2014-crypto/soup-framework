"""v297 (see resolution_predeclared.md): bounds on a drifting grain spacing (-> G) and smoothing length (-> alpha)."""
import numpy as np, json
H0 = 6.95e-11
out = {}
n_llr = max(abs(-8.1e-14), 2.23e-13) / (2 * H0)
n_bbn = max(0.06, 0.05) / (2 * np.log(4.3e8))
n = min(n_llr, n_bbn)
out['T1'] = dict(n_max_LLR=n_llr, n_max_BBN=n_bbn, n_max=n,
                 l_change_since={'BBN': (4.3e8)**n - 1, 'recombination': 1100**n - 1, 'z1': 2**n - 1})
d_esp = max(1.4e-6, 4.0e-6) / (12 * np.log(2.15))
d_clk = max(6.2e-17, 3.0e-17) / (12 * H0)
d = min(d_esp, d_clk)
out['T2'] = dict(nm_max_ESPRESSO=d_esp, nm_max_clocks=d_clk, nm_max=d, ratio_change_since_z1=2**(d) - 1,
                 ratio_change_since_recombination=1100**d - 1)
out['T3'] = 'resolution frozen since BBN: grain spacing changed < %.1f%% since recombination; grain/smoothing ratio < %.1e since z = 1' % (
    100 * out['T1']['l_change_since']['recombination'], out['T2']['ratio_change_since_z1'])
out['T4'] = 'conditional: l drifts with l_k fixed -> dalpha/alpha = 6 dG/G'
print(json.dumps(out, indent=1)); json.dump(out, open('resolution.json', 'w'), indent=1)
