# v332 euclidtable — pre-registered decision table for prediction 9 (Euclid + DESI final)

Pre-registered 11 Dec 2026, before any computation.

## Question
Prediction 9 says S8 decides which dark-energy drift mechanism (if any) is real: dark-matter drain (dec4, S8 ~0.79),
constant boundary tension (LCDM-like, ~0.81), or dark energy changing on its own (QCD, particle-rate, overshoot, ~0.83-0.84).
How precise must the coming measurements be to make that call, and do the planned surveys reach it?

## Models (frozen; no refitting of the mechanism parameters)
The five best fits of v330 growthtb (DESI DR2 BAO + compressed Planck + Pantheon+): LCDM, QCD, particle_rate, dec4_drain,
overshoot, rebuilt exactly as growthtb.py builds them. Same growth code and Planck-LCDM amplitude (sigma8 0.811).

## Observables tabulated per model
- S8 today.
- f sigma8 at z = 0.5, 0.9, 1.5.
- D_H/r_d and D_M/r_d at z = 1.5, 2.33, 3.0 (fractional difference from the LCDM fit).

## Assumed survey precisions (assumptions, stated in advance; the table is also given as required sigma, so these can be swapped)
- Euclid (DR3, lensing + 3x2pt): sigma(S8) between 0.002 (optimistic) and 0.004 (pessimistic).
- DESI final, Lyman-alpha BAO at z ~2.33: sigma ~0.7% on D_H/r_d and ~0.6% on D_M/r_d. Other high-z bins: 1%.
- f sigma8 (Euclid spectroscopic + DESI full shape): 2% per bin.

## Separation rule
Two models are "separated" by an observable if |difference| >= 3 x assumed sigma (the measurement lands on one prediction and
excludes the other at 3 sigma). Required sigma = |difference| / 3.

## Criteria
- E1 (classes by S8): smallest S8 gap between the three class centres (drain; constant; nearest DE-only model).
  PASS if required sigma >= 0.004 (Euclid pessimistic decides); PARTIAL if 0.002-0.004 (needs optimistic); FAIL if < 0.002.
- E2 (inside the DE-only group): can QCD, particle_rate and overshoot be told apart by ANY tabulated observable at the
  assumed precisions? PASS if every pair is separated by at least one observable; PARTIAL if some pairs; FAIL if none.
- E3 (expansion at z 2-3): largest fractional D_H or D_M difference between any drift model and LCDM at z = 2.33.
  PASS (independent check of the drift) if >= 2.1% for D_H or >= 1.8% for D_M; FAIL otherwise.
- Overall: DECISIVE if E1 PASS; the table is recorded whatever the outcome, as dated targets for prediction 9.
No criterion will be changed after computing. A wording flaw found later is recorded as "FAIL as worded".
