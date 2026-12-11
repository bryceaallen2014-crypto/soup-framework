# v305 pre-registration: route (b) - does the horizon ledger set light's strength? (membrane-paradigm match)
Filed 11 Dec 2026 (00:28 CST) before computing. User option 1 after v304.

## Idea
In the membrane paradigm a black-hole horizon behaves as a resistive sheet with surface resistance Z0 = 376.73 ohm (4 pi in Gaussian
units; Znajek 1977, Damour 1978, Thorne-Price-Macdonald). In Gyre H the horizon IS the ledger: a honeycomb of three-state grains (C22).
If light's strength lives on the ledger, the ledger read as a quantum conductor network must reproduce that sheet resistance:
  R_sheet(ledger) = Z0.   Each ledger link carries n quantum channels of conductance e^2/h (Landauer), R_link = h/(n e^2);
  a honeycomb network has R_sheet = c_net R_link (c_net expected sqrt 3, computed below). Since Z0 = 2 alpha h/e^2 exactly:
  alpha_pred = c_net / (2 n).   (A pure number: the ledger spacing drops out of a 2D sheet resistance.)
## Criteria (code/ledgerz.py)
- H0 (network check): solve a finite honeycomb resistor network numerically (strip, voltage across its length); R_sheet / R_link
  converges to c_net; expected sqrt 3 = 1.732 within 2%.
- H1 (the test): for n = 1 (one Landauer channel), 2 (spin) or 3 (three states), 1/alpha_pred must lie within a factor 2 of the target
  range 105.9 (grain scale, v201) - 137.04 (low energy). PASS if any n lands. Expectation: FAIL (1/alpha_pred ~ 1.2 - 3.5).
- Reported: the channel number n needed (~ 2 x 137 / c_net ~ 119-158), and whether any ledger number (3, 6, ln 3, 4 ln 3, 2 pi) gives it.
## Recorded limits
Membrane-paradigm resistance is a classical horizon property; reading it as a ledger conductance is an ASSUMPTION; Landauer channels per
link are not derived from the three-state rule; this does not tie alpha to G (the ledger fixes a pure number, not a scale). Like v201,
a fail adds to the record that alpha is an input.
