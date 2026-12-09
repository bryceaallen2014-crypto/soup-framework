# Pre-declared similarity rule (2026-12-04, before computing)
Each particle type is a pattern = a direction on a sphere (unit vector in 3D). The bubble is the north pole.
Similarity to the bubble = cos(angle to pole). Mass is a translation cost: ln m = ln M_family + kappa * (1 - similarity).
Lightest = most similar. Each family's three generations sit on one meridian (line of longitude), in EQUAL angular steps
Delta (same Delta for every family), starting at angle s_f from the pole (one start per family).
Free numbers for masses: kappa, Delta (shared) + s_f for 4 families = 6. Data: 8 log mass ratios (2 per family).
  Families: neutrinos (m1 = 2.28 meV, normal ordering), charged leptons, up quarks, down quarks (common-scale ratios
  ms/md = 20.0, mb/ms = 53.9; mc/mu = 588, mt/mc = 136; mu/me = 206.8, mtau/mmu = 16.82).
  PASS (masses): every one of the 8 log ratios reproduced within 10%.
Mixing: each family's three directions define its own axes (lightest first; second in the meridian plane; third
perpendicular). Mixing matrix = overlap of the two families' axes (quarks: up vs down; leptons: charged leptons vs
neutrinos). One extra number per sector: the longitude difference between the two families' meridians.
  Data: 3 quark angles (13.04, 2.38, 0.201 deg) and 3 lepton angles (33.6, 48.5, 8.53 deg). 2 free -> 4 checks.
  PASS (mixing): every angle within 25%.
No changes to this rule after seeing results.
