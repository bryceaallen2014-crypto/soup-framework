# EM at real stiffness, retry with a better updater — pre-declared (2026-12-07)
v97 was inconclusive: scrambled (hot) starts trapped flux that plain Metropolis could not remove.
New procedure (declared before running): Metropolis + 4 overrelaxation sweeps per Metropolis sweep (overrelaxation:
theta -> -2*phi - theta, phi = phase of the weighted staple sum; exact, energy-preserving), and the hot start is ANNEALED:
beta ramped linearly from 1.5 up to 8.37 over 1500 sweeps, then 300 sweeps at 8.37, then 240 measuring sweeps.
Cold start gets the same total number of sweeps at 8.37. 4D compact U(1), 8^4, same gap seed as v96/v97,
f in {0, 0.02, 0.05, 0.10, 0.20}. Lock strength chi(3,3).
V0 Validation gate: with NO gaps both starts must give chi(3,3) <= 0.02. If V0 fails, the run is again inconclusive and
   E1/E2 are not scored.
E1 EM free (chi33 <= 0.02 in both starts) at f = 0.02.
E2 EM free at every f <= 0.10.
E3 Report lowest locking f.
