"""v286 (see b2slip_predeclared.md): paper kill test for matter excess from a twist slip. Order-of-magnitude numbers."""
import numpy as np, json
Mpl, gs, YB = 1.22089e19, 106.75, 8.7e-11
H = lambda T: 1.66 * np.sqrt(gs) * T**2 / Mpl
pref = 45 / (2 * np.pi**2 * gs)
out = {}
# S1: electroweak axiogenesis by slips
T = 130.0; c = 0.1
thd = YB * T / (pref * c)                      # required thetadot at freeze-out
win = 0.03 / (2 * H(T))
out['S1'] = dict(thetadot_req_keV=thd * 1e6, H_GeV=H(T), window_GeV_inv=win, angle_req=thd * win, k_req=thd * win / (2 * np.pi))
out['S1']['grade'] = 'PASS' if out['S1']['k_req'] <= 10 else 'FAIL'
# S2: equilibrium charge frozen at nu_R washout freeze-out, slip spread over ~1 Hubble time
Y_of = lambda T, k=1, c=0.1: pref * c * 2 * np.pi * k * H(T) / T
Tf = YB / Y_of(1.0)                            # Y is linear in T
out['S2'] = dict(Y_per_GeV=Y_of(1.0), Tf_req_GeV=Tf, M1_req_GeV={str(z): Tf * z for z in (5, 10)},
                 sphaleron_ok=bool(Tf <= 1e12), seesaw_ok=bool(Tf * 10 <= 6e14), lower_ok=bool(Tf * 5 >= 1e9))
out['S2']['grade'] = 'PASS (conditional)' if all(out['S2'][k] for k in ('sphaleron_ok', 'seesaw_ok', 'lower_ok')) else 'FAIL'
# Yukawa needed for M1 with the heavier light mass scale (m ~ 0.05 eV), v = 174 GeV: M = y^2 v^2 / m
for z in (5, 10):
    M = Tf * z; out['S2'].setdefault('yukawa_for_M1', {})[str(z)] = float(np.sqrt(M * 0.05e-9 / 174.0**2))
# light-neutrino-mediated Delta L = 2 decoupling (context): Gamma = (3/pi^3) sum m^2 T^3 / v^4 = H
summ2 = 0.05**2 * 1e-18 + 0.0087**2 * 1e-18
out['context_DL2_decouple_GeV'] = float(1.66 * np.sqrt(gs) / Mpl / ((3 / np.pi**3) * summ2 / 174.0**4))
# S3: helicity growth from one slip in a conducting plasma
ap, sig = 0.01, 100.0
thd3 = 10 * 2 * np.pi * sig / ap**2            # in units of T
out['S3'] = dict(thetadot_req_over_T=thd3, slip_duration_times_T=2 * np.pi / thd3,
                 grade='FAIL' if 2 * np.pi / thd3 < 1 else 'PASS')
out['S0'] = dict(native_CPT_odd=['sense of a twist slip (thetadot sign)'], rejected=['static one-way twist: P-odd, not CPT-odd'], grade='PASS')
print(json.dumps(out, indent=1)); json.dump(out, open('b2slip.json', 'w'), indent=1)
