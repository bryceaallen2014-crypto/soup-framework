# R4 result (20 Dec 2026, 19:50 CT) - pre-declared in f440907; script sea/code/r4_search.py
PASS as a route by the pre-declared rule (minimal candidate with <= 4 multiplets exists): minimal count = 3.
Two minimal candidates (one-loop new content on two-loop SM base):
 A. 2 vector-like quark doublets Q(3,2,1/6) + 1 Weyl colour octet: meets at 1/alpha_U ~ 32.3 (spread 0.30) for M = 7.7e5 - 7.9e8 GeV.
    Out of collider reach.
 B. 1 vector-like Q + 1 Weyl colour octet + 1 complex scalar weak triplet: 1/alpha_U ~ 33.1 (spread 0.47) for M = 1 - 59 TeV
    (coloured >= 1.5 TeV; realistically >~2 TeV given LHC limits on octets and vector-like quarks). Partly testable (HL-LHC; a
    100 TeV collider covers most of it).
Proton decay (X bosons at the grain, alpha_U = 1/33): tau ~ 3.5e46 yr >> 2.4e34 yr. PASS.
Caveats (all recorded):
 - Look-elsewhere: 576 passing (content, mass) points at 3-4 multiplets. Passing is EASY; the route is allowed, not supported.
 - Minimality does not pick a unique answer (A and B tie at 3).
 - A stable colour octet would be excluded by heavy-isotope searches -> the octet needs a decay channel (Sea must supply one).
 - Two-loop effects of the new content not included (estimated small vs the +-1.5 window; to verify).
 - alpha_U itself is NOT derived. The bottleneck number moves from 1/alpha_s(grain) = 52 to 1/alpha_U(grain) ~ 32-33.
Status: R4 ALIVE. Sea prediction if adopted: new coloured particles exist below the grain (candidate B: 2-59 TeV).

## Choosing A vs B (20 Dec 20:10) - brainstorm, decision PROPOSED (awaiting user)
Clue 1, octet decay - does NOT discriminate. Neither A nor B lets the Weyl octet (8,1,0) decay at renormalisable level
(needs a coloured scalar; B's triplet is colourless, Q mixes with SM quarks but cannot carry the octet away). Leading SM-only
route: dimension-6 octet -> gluon + neutrino (lambda sigma G L H / Lambda^2). With Lambda = grain: tau ~ 1e37 s (M = 3 TeV),
~3e23 s (M = 1e8 GeV): effectively stable. A stable or slow coloured relic is excluded (heavy-isotope searches; decays after ~1 s
spoil BBN) UNLESS it was never produced (reheating below ~M/20). tau < 1 s needs a mediator below ~3e9 GeV (B) or ~1e12 GeV (A).
So both need either one more ingredient or a cold enough start; the Sea's hot QGP flash (S5) argues against "never produced",
more so for B (TeV) than A (1e6-1e9 GeV).
Clue 2, band purity - favours B. R4 needs extra ghosts that bend alpha2 and alpha3 but barely alpha1 (Delta b1 = 0.27 A, 0.13 B):
in S37d terms band ghosts with little twist. B is 2/3 twist-free (octet Y=0, triplet Y=0) and its two adjoints have the SAME
shape as the band carriers: a fermion copy of the gluon and a scalar copy of the W. Sea reading (PROPOSED): "each band also
holds one matter ghost in its own carrier shape" (cf. self-trapped strong field, em_strong_brainstorm.md; split-SUSY gluino/wino
are the established analogue). A is two ordinary-looking quark doublets + octet (less structure).
Clue 3, testability (method, not Sea): B at 2-59 TeV; a long-lived octet gives R-hadrons (LHC limits ~2-2.5 TeV).
PROPOSED: keep B, plus an added decay mediator below ~3e9 GeV to be named by the Sea. Kill for B: no octet-like coloured state up
to ~59 TeV (100 TeV collider), or a stable-relic signal ruled out at its required abundance.

## Decision + go-between (20 Dec 20:16-20:25)
User (20:16): candidate B CONFIRMED with the band-carrier reading (S38 in CORE.md).
Go-between PROPOSED: a scalar leptoquark phi(3,1,-1/3) at ~1e8-7e8 GeV - the Pati-Salam "lepton = 4th colour" link already in
S27b. Couplings: octet-quark-phi (lambda d^c phi) and phi-quark-lepton (q L phi*). Decay: octet -> d + q + lepton via off-shell phi.
Baryon number must forbid phi's diquark coupling (else proton decay far too fast at this mass).
Checks (one-loop on two-loop SM base, B at 2-20 TeV): unification survives, spread 0.8-1.1 (< 1.5), 1/alpha_U ~ 33.
Octet lifetime (y ~ 1): 2 TeV octet, phi 7e8 GeV -> 0.3 s; phi 1e8 -> 1e-4 s; phi 3e9 -> 100 s (too long). So M_phi <~ 7e8 GeV.
Flavour: dimension-6 effects suppressed by 1/M_phi^2 - below mu->e conversion reach (~1e7 GeV). Safe.
Signature: the octet decays in ~1e-7-0.3 s, i.e. DETECTOR-STABLE at colliders -> R-hadrons (slow, heavy, charged tracks);
current LHC limits ~2-2.5 TeV. Standing-prediction candidate (not yet hashed): a detector-stable colour octet + a heavy quark
doublet + a weak-triplet scalar between ~2.5 and ~20 TeV; a leptoquark near 1e8-1e9 GeV (unreachable).

## Two-loop check of candidate B + leptoquark (21 Dec 2026, 23:00 CT; sea/code/r4_twoloop.py)
Full two-loop gauge running (general Machacek-Vaughn coefficients; reproduces the SM b_i and b_ij exactly) with the new content
at thresholds (B at 2.5-20 TeV, leptoquark at 1e8-7e8 GeV); new-particle Yukawa couplings neglected.
Result: 1/alpha at the grain = [32.4-32.5, 32.9-33.9, 31.1-32.5]; spread 0.85-1.06 (< 1.5 window) -> PASS. 1/alpha_U = 32.1-33.0.
(An initial run mis-weighted the Weyl octet by 1/2 and gave spread ~3.1; corrected - the R4 search had used the right weight.)
