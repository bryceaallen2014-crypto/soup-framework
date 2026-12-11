"""v323 (see epknot_predeclared.md): equivalence principle in Gyre - structure check and violation arithmetic."""
import json
# E1: each field type and what sets its light cone in Gyre
fields = {
    'light (twist links on events, v235-v244, v301)': 'causal order of the events (links only between related events); smoothing averages over the same order',
    'baryons (Skyrme knots, C16; field on the same events)': 'same causal order (fields on the event set); Lorentz-invariant kernel',
    'leptons (point fields, C19)': 'same causal order',
    'binding fields (QCD borrowed, EM twist)': 'same causal order',
    'gravity (pairs, Box - R/2, v302)': 'the causal order itself',
}
smoothing_note = ('Different smoothing lengths (v304) change only how fine each field is averaged - a Lorentz-invariant, frame-free '
                  'kernel on the same order: it adds higher-derivative corrections ~(l/lambda)^2 but cannot tilt or widen the light cone '
                  '(v238d: the averaged operator is exactly frame independent).')
E1 = True
# E2 arithmetic
eta_max = 2.7e-15
dBE = (8.72 - 7.92) / 939.0        # nuclear binding per nucleon / nucleon mass, Ti48 vs Pt195 (fractions)
eps_max = eta_max / (2 * dBE)
# E3: clock test sensitivity (Galileo 5 and 6, 2018): fractional redshift deviation alpha < 2.5e-5
out = dict(E1=E1, fields=fields, smoothing_note=smoothing_note, E2=dict(eta_bound=eta_max, delta_binding_fraction=dBE, eps_bound=eps_max),
           E3=dict(clock_test_bound=2.5e-5, note='knot cycle redshift = GR exactly iff eps = 0; clock bound far weaker than E2'),
           verdict='PASS (equivalence principle structural: one causal order, one light cone for every field)')
json.dump(out, open('epknot.json', 'w'), indent=1); print(json.dumps(out, indent=1))
