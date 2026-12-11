"""v300 (see onerule_predeclared.md): one weight for light (triangles) and gravity (Benincasa-Dowker pairs)?"""
import mpmath as mp, json
mp.mp.dps = 40
BD = [mp.mpf(1), mp.mpf(-9), mp.mpf(8), mp.mpf(-4) / 3]
PS = [mp.mpf(1), mp.mpf(-9) / 5, mp.mpf(7) / 10, mp.mpf(-1) / 15]
mom = lambda c, s: sum(ck * mp.gamma(k + s) for k, ck in enumerate(c))
dmom = lambda c, s: sum(ck * mp.diff(mp.gamma, k + s) for k, ck in enumerate(c))
out = {}
out['U1'] = dict(BD={str(s): float(mom(BD, s)) for s in (0.5, 1, 1.5)}, Pstar={str(s): float(mom(PS, s)) for s in (2, 2.5, 3)},
                 BD_at_2=float(mom(BD, 2)))
out['U1_pass'] = all(abs(v) < 1e-12 for v in list(out['U1']['BD'].values()) + list(out['U1']['Pstar'].values()))
S = [0.5, 1, 1.5, 2, 2.5, 3]
def solve(deg):
    # unknowns c1..c_deg with c0 = 1
    A = mp.matrix(len(S), deg); b = mp.matrix(len(S), 1)
    for i, s in enumerate(S):
        b[i] = -mp.gamma(s)
        for k in range(1, deg + 1): A[i, k - 1] = mp.gamma(k + s)
    return A, b
A3, b3 = solve(3)
# least-squares residual for the cubic
x3 = mp.lu_solve(A3.T * A3, A3.T * b3); r3 = mp.norm(A3 * x3 - b3)
out['U2'] = dict(cubic_residual=float(r3), exists=bool(r3 < 1e-20))
A6, b6 = solve(6); q = [mp.mpf(1)] + list(mp.lu_solve(A6, b6))
out['U3'] = dict(Q=[float(v) for v in q], checks={str(s): float(mom(q, s)) for s in S},
                 G_BD=float(dmom(BD, 1.5)), G_Q=float(dmom(q, 1.5)), L_Pstar=float(dmom(PS, 3)), L_Q=float(dmom(q, 3)))
u = out['U3']
out['U3_pass'] = bool(abs(u['G_Q']) > 1e-12 and abs(u['L_Q']) > 1e-12 and mp.sign(u['G_Q']) == mp.sign(u['G_BD']) and mp.sign(u['L_Q']) == mp.sign(u['L_Pstar']))
out['U3_ratios'] = dict(G_Q_over_G_BD=u['G_Q'] / u['G_BD'], L_Q_over_L_Pstar=u['L_Q'] / u['L_Pstar'])
print(json.dumps(out, indent=1)); json.dump(out, open('onerule.json', 'w'), indent=1)
