# Result: lightning-channel coalescence Lundquist test - 20 Dec 2026, 22:55 CT (pre-declared in previous commit)
By the LETTER of the declared rule: max S = 2.2e4 (I = 100 kA, r = 3 mm, sigma = 3e4 S/m, rho = 0.01, L = 10 m) -> formal PASS.
But that corner is not self-consistent: it uses the field at the channel edge (6.7 T) with a sheet 10 m long; at 10 m spacing the
field between channels is ~mPa-scale (~4 mT). The declared rule had a flaw (B and L chosen independently).
Self-consistent geometry (reconnection sheet forms when channels nearly touch: L ~ 2-10 channel radii, B ~ edge field):
max S ~ 100 -> FAIL by ~100x. Recorded verdict: FAIL (with the rule flaw stated openly, not hidden).
Meaning: lightning channels are too resistive/collisional for plasmoid-chain formation by coalescence. Reconnection can still
happen (Sweet-Parker, slow), but the "knot nursery" route via plasmoid instability does not work in ordinary channel plasma.
