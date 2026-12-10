# v237 pre-registration: quantum ring exchange on a RANDOM grain graph - does light come out with one speed?
Filed 10 Dec 2026 before any code was run. Follows v235 (geometric light on random points) and v236 (classical ice rule passes).

## Question
v235 used geometry-aware weights (lengths, volumes). A grain graph does not know geometry: its quantum dynamics is ring exchange
with ONE uniform strength on every smallest loop (Delaunay triangle). In the Coulomb phase this is compact U(1) gauge theory,
H = (U/2) sum_e E_e^2 - K sum_f cos((curl A)_f), whose low-energy limit is harmonic: photon frequencies omega^2 = U K lambda with
lambda the eigenvalues of the UNWEIGHTED combinatorial curl-curl operator C^T C on non-gradient fields. Question: with uniform rules
on random grains, is the long-wavelength light still massless, linear (one speed), and the same in every direction?

## Model
Periodic Delaunay graph of N random points in the unit 3-torus (sizes N = 2000 and 6000). C = face-edge incidence (+-1) over all
Delaunay triangles. Gradients removed by adding mu * D D^T (D = edge-vertex incidence) with mu chosen so gradient modes lie far above
the window; each reported mode is checked to be transverse (|D^T v| / |v| < 1e-6). Lowest 60 nonzero modes by shift-invert.

## Criteria
- Q1 (gauge): C D = 0 exactly (integer check) - gradients cost no ring-exchange energy.
- Q2 (massless, linear, one speed): at N = 6000 the lowest transverse modes form clusters of 12, 24, (16) like continuum light on the
  torus, with mean omega(shell 2)/mean omega(shell 1) within 5% of sqrt2 and omega(shell 3)/omega(shell 1) within 5% of sqrt3.
  Cluster boundaries taken from the largest gaps in the sorted list; no localized low "rattler" modes below the first cluster.
- Q3 (isotropy improves with size): relative spread (std/mean of omega) inside the 12-mode cluster < 5% at N = 6000 and smaller than
  at N = 2000.
Reported, not graded: the speed in grain units, c / (U K)^(1/2) per mean grain spacing.

## Recorded limits
Harmonic (spin-wave) level: assumes the Coulomb phase (v236) and small fluctuations; no exact quantum diagonalization. Ratio U/K, and
so the emergent fine-structure constant, is a free input here. Random space, not spacetime.
