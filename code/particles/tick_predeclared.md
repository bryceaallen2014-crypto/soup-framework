# 'One 3D tick = one bit of entropy': can time-as-entropy fix K/U ~ 20.5? — pre-declared (2026-12-07)
Picture (Bryce): the 2D side holds all arrangements timelessly; 3D reads them in the most logical way; time is counted like
entropy. Translation: K/U = how many timeless ring-reads it takes to produce one bit of 3D entropy (one tick).
Honest note: no unique rule follows; TWO intensive counting rules are declared now (two tries), before computing:
R1 Pauling: K/U = (rings per node) / (equilibrium entropy per node in bits). Rings per node = 2 (counted: 1024 hexagons / 512
   nodes in v84); ice entropy per node = log2(3/2) = 0.585 bits (Pauling) -> R1 = 3.42 (computable by hand; stated here).
R2 Flippable: only rings whose 6 arrows alternate can change; reading a ring yields a bit only if it is flippable, so
   K/U = 1 / p_flip, with p_flip = equilibrium fraction of flippable rings, measured by worm sampling of the diamond ice sea.
Target: K/U = 20.46 (hypercharge, v87). PASS for a rule if within 5% (19.4 - 21.5). Either passing would be noteworthy;
two tries roughly double the chance of a coincidence.
