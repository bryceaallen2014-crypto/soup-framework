"""v287 (see b2sign_predeclared.md): chemical-equilibrium sign check for route B (exact rational arithmetic)."""
import sympy as sp, json
G = 3
names = [f'Q{i}' for i in range(G)] + [f'u{i}' for i in range(G)] + [f'd{i}' for i in range(G)] + \
        [f'l{i}' for i in range(G)] + [f'e{i}' for i in range(G)] + ['H']
idx = {n: k for k, n in enumerate(names)}
g = [6] * G + [3] * G + [3] * G + [2] * G + [1] * G + [4]
N = len(names)

def vec(d):
    v = [0] * N
    for k, x in d.items(): v[idx[k]] += x
    return v

def solve(yuk_u, yuk_d, yuk_e, ckm_pairs, washout, S, charge_values=None, lmix=()):
    P, src = [], []
    P.append(vec({**{f'Q{i}': 3 for i in range(G)}, **{f'l{i}': 1 for i in range(G)}})); src.append(S)       # weak sphaleron
    P.append(vec({**{f'Q{i}': 2 for i in range(G)}, **{f'u{i}': -1 for i in range(G)}, **{f'd{i}': -1 for i in range(G)}})); src.append(0)
    for i in yuk_u: P.append(vec({f'u{i}': -1, f'Q{i}': 1, 'H': 1})); src.append(0)
    for i in yuk_d: P.append(vec({f'd{i}': -1, f'Q{i}': 1, 'H': -1})); src.append(0)
    for i in yuk_e: P.append(vec({f'e{i}': -1, f'l{i}': 1, 'H': -1})); src.append(0)
    for i, j in ckm_pairs: P.append(vec({f'Q{i}': -1, f'Q{j}': 1})); src.append(0)
    for i, j in lmix: P.append(vec({f'l{i}': -1, f'l{j}': 1})); src.append(0)
    for w in washout:   # w: dict flavour -> weight (a flavour direction); process l_w + H -> N
        P.append(vec({**{f'l{i}': -c for i, c in w.items()}, 'H': -1})); src.append(0)
    Pm = sp.Matrix(P)
    Cs = Pm.nullspace()                                   # conserved charges C (acting on n): Pm * C = 0
    mu = sp.symbols('m0:%d' % N)
    eqs = [sum(Pm[r, c] * mu[c] for c in range(N)) - src[r] for r in range(Pm.rows)]
    nvec = [g[k] * mu[k] for k in range(N)]
    for k, C in enumerate(Cs):
        val = 0 if charge_values is None else charge_values(C)
        eqs.append(sum(C[c] * nvec[c] for c in range(N)) - val)
    sol = sp.solve(eqs, mu, dict=True)
    assert len(sol) == 1, 'not unique'
    s = sol[0]; n = [sp.nsimplify(g[k] * s[mu[k]]) for k in range(N)]
    B = sum(n[idx[f'{q}{i}']] for q in 'Qud' for i in range(G)) / 3
    L = sum(n[idx[f'{x}{i}']] for x in 'le' for i in range(G))
    Y = sum(sp.Rational(1, 6) * n[idx[f'Q{i}']] + sp.Rational(2, 3) * n[idx[f'u{i}']] - sp.Rational(1, 3) * n[idx[f'd{i}']]
            - sp.Rational(1, 2) * n[idx[f'l{i}']] - n[idx[f'e{i}']] for i in range(G)) + sp.Rational(1, 2) * n[idx['H']]
    return sp.simplify(B), sp.simplify(L), sp.simplify(Y)

S = sp.Symbol('S'); allg = range(G); ckm_all = [(0, 1), (1, 2)]
out = {}
# T1a: EW regime, sourced
B, L, Y = solve(allg, allg, allg, ckm_all, [], S)
out['T1_EW'] = dict(B_over_S=str(sp.simplify(B / S)), L_over_S=str(sp.simplify(L / S)), Y=str(Y))
kEW = sp.simplify(B / S)
out['T1_pass_7279'] = bool(sp.Abs(kEW) == sp.Rational(72, 79))
# T1b: unbiased, B/3 - L_i = 1/3 each -> B = 28/79 (B - L). Charges: identify via projection: use charge values from a reference vector.
def cv(C):
    # value of charge C for the state with B/3 - L_i = 1/3: express C in basis {Y, B/3-L_i}; C.n for n chosen as ... use symbolic trick below
    return None
# do T1b by direct construction: impose Y = 0 and B/3 - L_i = 1/3, plus equilibrium conditions with S = 0
mu = sp.symbols('m0:%d' % N); nvec = [g[k] * mu[k] for k in range(N)]
eq = []
for i in allg: eq += [mu[idx[f'u{i}']] - mu[idx[f'Q{i}']] - mu[idx['H']], mu[idx[f'd{i}']] - mu[idx[f'Q{i}']] + mu[idx['H']],
                      mu[idx[f'e{i}']] - mu[idx[f'l{i}']] + mu[idx['H']]]
eq += [mu[idx['Q0']] - mu[idx['Q1']], mu[idx['Q1']] - mu[idx['Q2']], sum(3 * mu[idx[f'Q{i}']] + mu[idx[f'l{i}']] for i in allg)]
Bn = sum(nvec[idx[f'{q}{i}']] for q in 'Qud' for i in allg) / 3
Yn = sum(sp.Rational(1, 6) * nvec[idx[f'Q{i}']] + sp.Rational(2, 3) * nvec[idx[f'u{i}']] - sp.Rational(1, 3) * nvec[idx[f'd{i}']]
         - sp.Rational(1, 2) * nvec[idx[f'l{i}']] - nvec[idx[f'e{i}']] for i in allg) + sp.Rational(1, 2) * nvec[idx['H']]
eq += [Yn] + [Bn / 3 - (nvec[idx[f'l{i}']] + nvec[idx[f'e{i}']]) - sp.Rational(1, 3) for i in allg]
s = sp.solve(eq, mu, dict=True)[0]; Bv = sp.nsimplify(Bn.subs(s))
out['T1_unbiased_B_over_BmL'] = str(Bv); out['T1_pass_2879'] = bool(Bv == sp.Rational(28, 79))

# T2: route B regimes at T ~ 5e9 GeV (generation index 0 = first, 2 = third)
regimes = {
 'main':        dict(yu=[1, 2], yd=[2], ye=[2], ckm=[(1, 2)], wash=[{0: 1}, {1: 1}, {2: 1}]),
 'a_s_mu_fast': dict(yu=[1, 2], yd=[1, 2], ye=[1, 2], ckm=[(1, 2)], wash=[{0: 1}, {1: 1}, {2: 1}]),
 'b_tau_only':  dict(yu=[1, 2], yd=[2], ye=[2], ckm=[(1, 2)], wash=[{2: 1}]),
 'c_emu_only':  dict(yu=[1, 2], yd=[2], ye=[2], ckm=[(1, 2)], wash=[{0: 1}], lmix=[(0, 1)]),   # e-mu coherent doublet: fast l0<->l1, washed
}
for k, r in regimes.items():
    B, L, Y = solve(r['yu'], r['yd'], r['ye'], r['ckm'], r['wash'], S, lmix=r.get('lmix', ()))
    assert Y == 0, k
    Bfin = sp.Rational(28, 79) * (B - L)
    kB = sp.simplify(Bfin / S)
    out['T2_' + k] = dict(BmL_over_S=str(sp.simplify((B - L) / S)), Bfinal_over_S=str(kB), Y=str(Y),
                          sigma=int(sp.sign(kB / kEW)), c_eff=float(sp.Abs(kB) / 6))
sig = {out['T2_' + k]['sigma'] for k in regimes}
out['T2_sigma_robust'] = len(sig) == 1; out['sigma'] = sig.pop() if len(sig) == 1 else None
out['T4'] = ('CONSISTENT' if out['sigma'] == 1 else 'FAIL') if out['sigma'] is not None else 'UNDETERMINED'
print(json.dumps(out, indent=1)); json.dump(out, open('b2sign.json', 'w'), indent=1)
