# Soup framework: addendum 1 to the registered predictions

Dated 2026-12-04 (afternoon, US Central). Amends "Soup framework: registered predictions" (2026-12-04, SHA-256 3972599e705acfd12cdf940e0e2d54edafcd8e4b1320ac0540d3ca82702fd75d). The original record is unchanged and stays valid as it stood. This addendum records one rule change made after it, the reason, and the updated numbers. Code: soup_framework_code_v15.zip (mavan.py, addendum.py, addendum_numbers.json).

## What changed

The original record fixed the relaxation time at 2.81 Gyr: 1/H when a lightest neutrino of constant mass 2.28 meV becomes non-relativistic. Follow-up work found that, in this framework, the lightest neutrino's mass should follow the free (untied) medium: m1(z) = m1(today) x (free density then / free density today)^(1/4). The mass therefore grows with time, the neutrino becomes non-relativistic later, and the timing and the fit must be solved together.

The self-consistent solution gives a relaxation time of 3.66 Gyr (floor mass 2.28 meV) or 3.33 Gyr (knot-balance mass 2.55 meV). With the timing left completely free, the data prefer 3.52 Gyr. The fit is marginally better than with the old rule (delta chi^2 -0.55 on the fast likelihood). No new fitted number was added. The response strength is still the one fitted number, now about 5.5-5.9.

## Updated numbers (relaxation time 3.2-3.8 Gyr)

| # | Original | Updated | Note |
|---|---|---|---|
| P1 Dark energy at z = 2 | 46% (68%: 44-51; 95%: 42-59) | 45% (68%: 44-47; 95%: 42-49) | Tighter; falsification test unchanged |
| P2 Dark-energy peak | 1.07x (1.03-1.14) at z = 0.63 (0.58-0.68) | 1.10x (1.09-1.11) at z = 0.63 (0.60-0.66) | Inside the original range; test unchanged |
| P3 Switch-on (10% level) | z = 4.4 (4.3-5.0) | z = 4.4 (4.35-4.43) | Unchanged centre |
| P8 S8 | 0.79 (0.78-0.80) | 0.79 (0.78-0.80) | Unchanged |
| P9 Dark-matter change | -9% (-14 to -5) | -11% (-14 to -7) | Slightly larger |

P4-P7 and P10-P14 are unchanged. The falsification conditions in the original record all still apply as written.

## New predictions

| # | Quantity | Prediction | Falsified if |
|---|---|---|---|
| P15 | Lightest neutrino mass history | Grows with the free medium: about 0.5x today's value at z = 5, 0.78x at z = 3, about 1.06x at z = 1 (peak), effectively zero at recombination. The change in total neutrino mass is under 3 meV at all times. | A lightest-neutrino mass shown to be constant back to z > 3 (beyond current reach), or a total-mass difference between early (CMB) and late (galaxy) measurements of more than 10 meV attributed to neutrinos |
| P16 | Heavier neutrino masses | Do not follow the dark-energy history (a stability argument shows the heaviest would form "nuggets" if they did) | Evidence that the heavier neutrino masses (about 9 and 50 meV) vary with cosmic time or track dark energy |

## Honesty note

The new timing rule was adopted after its consequences for the fit were computed (same day). The change is small and within the earlier stated ranges, but it should be counted as a model revision, not as a successful prediction.
