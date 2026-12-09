# R1/R2 electron: small knot with a light mode (started 2026-12-09 evening, Claude under delegation)
Constraints: radius < 2.8e-19 m (LEP); mass 0.511 MeV much lighter than hbar c / size (~700 GeV); spin 1/2; charge -1; no excited
electron below ~5.6 TeV (LHC, as recorded in dirac_predeclared.md); g - 2 agrees with QED.
Candidates: (A) electroweak-scale soliton core + light zero mode (Jackiw-Rebbi; earlier zeromode result: lightness natural, value not derived);
(B) Hopf knot of the n projection with its own stiffness; (C) the electron is not a knot but a mode of the layer (point-like by construction).

## v191 (pre-registered, code/ewcore_predeclared.md): candidate A at QCD-like coupling - FAIL (T2), T1 marginal
- Scale s = v / f_pi = 2645. T1 size: 2.2e-19 m (ANW radius) PASS; 3.2e-19 m (scaled measured radius) FAIL by 13%. MARGINAL.
- T2 first excitation: 775 GeV vs ~5.6 TeV limit. FAIL.
- Fix (not yet tested, would be variant 2): a stiffer Skyrme coupling, e about 1.9x the QCD-like value (~10.5), lifts the excitation to
  5.6 TeV and shrinks the core to ~1.2-1.6e-19 m. That is one fitted number; it would need a reason.
- Reading: an electroweak-scale core is in the right neighbourhood (size passes), but its excited states come out too light unless the
  coupling is about twice QCD's. Candidates B and C untested.
