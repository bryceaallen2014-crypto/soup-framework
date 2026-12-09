# Soup framework — registered predictions and full test record (upload package)

Author: Bryce. Package version v79, prepared 2026-12-07.

## What to upload to Zenodo
1. This zip (soup_framework_code_v79.zip): all code, pre-registered rule files and results, passes and failures.
2. The short paper as PDF, exported from the doc "Cosmic birefringence of alpha/2 from one full twist of the vacuum medium"
   (doc menu -> Export -> PDF).
Suggested upload type: Publication -> Preprint (paper) with the zip as a second file; licence CC-BY-4.0.
Suggested keywords: cosmic birefringence, CMB polarization, parity violation, emergent gauge fields, holography.

## How to verify the record
Every pre-registered rule file is listed with its SHA-256 in soup_predictions_SHA256.txt (append-only, chronological).
Anyone can recompute: sha256sum <file>. The Zenodo DOI date fixes when this record was public.

## Main registered predictions (open; can be confirmed or falsified)
| Prediction | Value | File | SHA-256 (prefix) |
|---|---|---|---|
| CMB birefringence angle | beta = alpha/2 = 0.20905 deg, positive, frequency-, direction-, time-independent | birefringence_derivation.md | 647537d9 |
| Birefringence sign check | beta > 0 (~90%) | sign_recheck.md | 8f6a56c1 |
| Reionisation vs recombination angle | ratio 0.999 (within 1%) | release_predeclared.md | c51de78a |
| Baryon sizes (36-bit rule) | R = 783.6 MeV fm / M (e.g. Omega- 0.469 fm) | baryon36_predeclared.md | ee3841fc |
| Rival size rule (pressure pocket) | R ~ M^(1/3); already disfavoured by lattice QCD | pocket_predeclared.md | 15375586 |
| Strong coupling target | alpha_s^-1(reduced Planck) = 51.21 +/- 0.06 (target, not prediction) | running_predeclared.md | cf34d925 |

## Disclosures
- The birefringence value was written after measurements in the 0.2-0.4 deg range were known (not blind).
- Many structural results reproduce known physics (Su-Schrieffer, anomaly cancellation, Haldane/Kaplan, Kitaev-Preskill,
  Levin-Wen string-nets, Jacobson entanglement equilibrium); see literature_positioning.md.
- Failed tests are kept; see README_HANDOFF.md for the chronological log.
