# Does the soup's own EM sea (diamond ice) shrug off 2.6% gaps? — pre-declared (2026-12-07)
v96-v99 used a textbook stand-in (compact U(1)). This tests the model's own EM sea: the diamond ice sea of v80/v84.
Gaps: remove a fraction f of nodes (and all their bonds). Neighbours of a removed node keep 3 (or fewer) bonds and cannot
satisfy 2-in-2-out: they must carry a half-size charge (+-1, full charge = +-2): the known "orphan / ghost" charges of
diluted spin ice. Their signs can change (charge moves along flipped strings), so they may screen the field like a metal.
Method (as v93 B): charge cost J*Q^2/4 per node, J = 6, T = 1; a full charge +2 pinned at the centre; single bond flips +
charge-preserving loop moves; Q_enc(r) = net charge within radius r (= flux through that sphere, Gauss's law).
f in {0, 0.01, 0.026, 0.05}; same box as v93 (1728 nodes), 2500 sweeps (500 burn-in).
V1 Control f = 0: mean Q_enc over r in [3,5] >= 1.2 (field reaches out).
V2 f = 0.026: mean Q_enc over r in [3,5] >= 1.2 -> the EM sea is NOT screened by the gaps -> justification holds.
V3 Report the trend over f and the orphan-charge density.
My expectation, stated now: V2 FAILS (orphan charges screen the field at this density). If so, option 2 (gaps in
neutral pairs) or option 3 (separate layers) is needed.
