# Result: octet partner (pre-declared 0804527, pushed before running) - 26 Dec 2026
VERDICT (declared rule): MOVED. SEA-P12 cannot keep its registered masses if the octet gets a partner; unification survives with a different spectrum.
Code check: reproduces r4_twoloop.py (32.45 / 33.25 / 31.52).
- D1 direct swap FAIL at all 8 points: 1/alpha3 falls to 18-20 while the others stay at 32-34 (spread 8.5-9.7, limit 1.5).
- D2 heavy octet PASS: Dirac octet at 3e10-1.6e13 GeV with doublet and triplet still at 2.5-20 TeV (best spread 0.25). It decays at once. The octet would
  never be seen at a collider: P12's main signature (slow heavy tracks) is lost. One free mass tuned to one mismatch: allowed, not evidence.
- D3a (Dirac octet + leptoquark): 30 of 560 contents pass; smallest have 3 multiplets: O+Q+W, O+W+sW, O+L+W (W = fermion triplet, sW = scalar triplet).
  D3b (no octet): 8 of 2380 pass, smallest 4 multiplets.
- Noticed AFTER the run: O+W+sW is made only of force-carrier shapes with no twist (closest to S38's wording), one common mass ~1e5-1e8 GeV. Passing is easy
  (~5%), and this mass is out of collider reach.
## Comparison of the two fixes
(a) nearly-Dirac: keeps P12 as registered. S62 is untouched: the Majorana mass changes n by 6, and 6 keeps both the colour grouping (mod 3) and the flip
    (mod 2). Neutrinos split into close pairs, which solar and astrophysical neutrinos can test. Cost: P1b's "never" becomes "never observable"; washout of
    the B - L excess not checked. The split's size depends on unknown couplings.
(b) partner octet: exactly Dirac, but P12 must be retired untested and its best signature goes with it.
Recommendation: (a). It changes least and keeps the testable prediction. Awaiting user.
Code: sea/code/octetpartner.py
