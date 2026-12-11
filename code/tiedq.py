"""v303 (see tiedq_predeclared.md): tie light's and gravity's couplings on the shared weight Q."""
import json, math
q = json.load(open('qweight.json')); c = json.load(open('qcurv.json'))
alpha = 1 / 137.035999; lP = 1.616255e-35
lam = c['Q']['lam']; CL = abs(q['S0_Q']) * 0.1**3
T1 = lam > 0  # gravity kappa>0 (BD convention, lambda>0) and Q light kappa>0 (v301): agree
lk = lambda eps: lP * math.sqrt(eps / (alpha * lam * CL))
lk_max = lk(1.0); lo, hi = 1.2e-22, 1e-19
T2 = lk_max * 1000 >= lo
alpha_needed = lP**2 / (lam * CL * lo**2)          # eps = 1, l_k at the lower edge
eps_needed = (lo / lP)**2 * alpha * lam * CL
out = dict(lambda_Q=lam, C_L=CL, lk_max_m=lk_max, lk_max_over_lP=lk_max / lP, window_m=[lo, hi],
           shortfall_orders=math.log10(lo / lk_max), alpha_implied_at_window_edge=alpha_needed,
           eps_needed=eps_needed, T1=T1, T2=T2)
print(json.dumps(out, indent=1)); json.dump(out, open('tiedq.json', 'w'), indent=1)
