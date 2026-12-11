"""v304 (see twoscale_predeclared.md): one coupling on Q, separate smoothing scales for pairs (gravity) and triangles (light)."""
import json, math
t = json.load(open('tiedq.json'))
alpha = 1 / 137.035999; lP = 1.616255e-35
A = alpha * t['lambda_Q'] * t['C_L'] / lP**2
lo, hi, lg_max = 1.2e-22, 1e-19, 5.2e-5
def l_of(lL, lg): return (A * lL**12 / lg**6) ** 0.25
# E: minimum l_g allowed for given l_L is where l = min(l_L, l_g); check edges
def lg_min(lL):  # need l <= lL and l <= lg
    a = (A * lL**8) ** (1 / 6)        # l <= lL
    b = (A * lL**12) ** (1 / 10)      # l <= lg
    return max(a, b)
E_rows = {f'{lL:.1e}': lg_min(lL) for lL in (lo, 1e-21, 1e-20, hi)}
E = any(v <= lg_max for v in E_rows.values())
# D2: l = ledger spacing
l = 2 * math.sqrt(math.log(3)) * lP
def lg_D2(lL): return (A * lL**12 / l**4) ** (1 / 6)
D2_rows = {}
for lL in (lo, 1e-21, 1e-20, hi):
    lg = lg_D2(lL); D2_rows[f'{lL:.1e}'] = dict(l_g=lg, eps_L=(l / lL)**4, eps_g=(l / lg)**4, ok=lg <= lg_max)
lL_edge = (lg_max**6 * l**4 / A) ** (1 / 12)
D2 = any(r['ok'] for r in D2_rows.values())
out = dict(A=A, E_lg_min_by_lL=E_rows, E=E, D2_ledger_l_m=l, D2_rows=D2_rows, D2=D2,
           D2_narrowed_window_m=[lo, min(hi, lL_edge)], D2_lg_range_m=[lg_D2(lo), lg_D2(min(hi, lL_edge))],
           new_number_predicted=False)
print(json.dumps(out, indent=1)); json.dump(out, open('twoscale.json', 'w'), indent=1)
