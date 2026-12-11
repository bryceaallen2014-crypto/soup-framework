"""v322 (see ladder26_predeclared.md): ladder beta = n alpha/2 and sign vs 2025-2026 data."""
import json, math
a2 = 0.20913; a6 = a2 / 3
data = {'J_joint_ACTxPlanck': (0.277, 0.057), 'A_ACT_DR6': (0.215, 0.074), 'W_WMAP9_PlanckPR4': (0.342, 0.0925),
        'Planck_block_of_J': (0.387, 0.094), 'ACTxACT_block_of_J': (0.207, 0.073)}
def post(b, s):
    L = {n: math.exp(-0.5 * ((b - n * a2) / s)**2) for n in range(4)}; Z = sum(L.values()); return {str(n): L[n] / Z for n in L}
out = {}
for k, (b, s) in data.items():
    out[k] = dict(beta=b, sigma=s, sigma_from_rung1=(b - a2) / s, sigma_from_rung0=b / s, sigma_from_rung2=(b - 2 * a2) / s, P_n=post(b, s))
b, s = data['J_joint_ACTxPlanck']
out['L1'] = abs(b - a2) < 2 * s; out['L2'] = b / s > 3
m = round(b / a6); out['L3'] = dict(nearest_alpha6_rung=m, rung_value=m * a6, LR_alpha6_over_alpha2=math.exp(-0.5 * ((b - m * a6) / s)**2) / math.exp(-0.5 * ((b - a2) / s)**2),
                                    sigma_needed_3sig_separation=(4 * a6 - a2) / 3)
out['L4_rule'] = 'killed if |beta-0.2091|>3 sigma and nearest other alpha/2 rung >3 sigma; confirmed-as-ladder if within 1 sigma with sigma<=0.02 deg'
out['verdict'] = 'PASS' if (out['L1'] and out['L2']) else 'FAIL'
json.dump(out, open('ladder26.json', 'w'), indent=1); print(json.dumps(out, indent=1))
