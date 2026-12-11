"""v289 (see glueknot_predeclared.md): Faddeev-Skyrme knot energy ratios vs lattice SU(3) glueball ratios."""
import json
knots = {1: 1.204, 2: 1.967, 3: 2.754, 4: 3.445}
glue = [('0++', 3.405), ('2++', 4.894), ('0-+', 5.276), ('0++*', 5.855), ('1+-', 6.065), ('2-+', 6.32), ('2++*', 6.788),
        ('3+-', 7.27), ('0-+*', 7.29)]
g0 = glue[0][1]; out = {}
r_k = {q: knots[q] / knots[1] for q in knots}
r_g = {n: m / g0 for n, m in glue}
out['knot_ratios'] = r_k; out['glue_ratios'] = r_g
d1 = r_k[2] / r_g['0++*'] - 1
out['G1'] = dict(knot=r_k[2], glue=r_g['0++*'], dev=d1, grade='PASS (weak, G4)' if abs(d1) <= 0.10 else 'FAIL')
g2 = []
for k in (2, 3, 4):
    n, m = glue[k - 1]; g2.append(dict(knot_Q=k, glueball=n, knot=r_k[k], glue=m / g0, dev=r_k[k] / (m / g0) - 1))
out['G2'] = dict(pairs=g2, grade='PASS' if all(abs(p['dev']) <= 0.15 for p in g2) else 'FAIL')
nk = sum(1 for q in knots if knots[q] < 2 * knots[1]); ng = sum(1 for n, m in glue if m < 2 * g0)
out['G3'] = dict(knots_below_2gap=nk, glueballs_below_2gap=ng, grade='PASS' if max(nk, ng) <= 2 * min(nk, ng) else 'FAIL')
out['G4_q34'] = 2 ** 0.75
print(json.dumps(out, indent=1)); json.dump(out, open('glueknot.json', 'w'), indent=1)
