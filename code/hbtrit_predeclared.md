# v307 pre-registration: HB1 kill test 2 - one trit per ledger cell: how noisy is the field read out inside?
Filed 11 Dec 2026 (01:05 CST) before computing. User option 1 after v306.

## Method (code/hbtrit.py; same sphere, cells and Kirchhoff rebuild as v306)
Real field phi = cos(k n.x) (physical fields are real). The honeycomb's two sublattices carry the two boundary numbers the rebuild
needs: sublattice A one trit for phi, sublattice B one trit for d_n phi / k, so the area per trit is a^2 = 4 pi / (2 N).
Each trit is a stochastic rounding of its value v in [-1, 1]: value sign(v) with probability |v|, else 0 (mean exactly v, variance
|v|(1 - |v|) <= 1/4). Rebuild at 50 random interior points (|x| < 0.5), 4 independent trit draws, kR = 10, f = 8, 16, 32, 64.
Noise sigma = rms |phi_trit - phi_exact| (amplitude 1). Fit sigma = c_N (ka)^p.
Expectation stated now (rough analytic estimate): p = 1, c_N ~ 0.2 (sigma^2 ~ sum w^2 var |K|^2 ~ (ka)^2 / (8 pi)).
## Criteria
- T0 (check): the trit noise falls as more trits are used: p between 0.8 and 1.2.
- T1 (strict, worst case): read the noise as a random speed offset delta v / v ~ sigma = c_N (E a / hbar c)^p, kept coherent along a
  photon's whole path. With a = 2.096 l_P (hbar c / a = 5.83e18 GeV) the noise scale E_N = 5.83e18 GeV / c_N^(1/p) must exceed
  3.4e19 GeV (= 2.8 E_Planck, Vasileiou et al. 2015, stochastic linear Lorentz violation from GRB 090510).
  For p = 1 this needs c_N < 0.17. Expectation: MARGINAL (c_N ~ 0.2 estimated).
- T2 (realistic, reported): the noise is random from wavelength to wavelength, so along a path of length D it averages down by
  sqrt(lambda / D); report E_N for a 30 GeV photon over 1.5e26 m (GRB 090510's distance).
- Verdict: PASS if T1 passes; PARTIAL if only T2 passes; FAIL if T2 fails.
- Reported: the holographic capacity check - bulk modes up to energy E in a Hubble volume vs trits on the Hubble horizon
  (Cohen-Kaplan-Nelson-type limit; not a kill: holography limits total entropy, not single-mode energies).
## Recorded limits
Stochastic rounding is one choice of trit code (a smarter code, e.g. error diffusion, would cut the noise); static frozen trits;
scalar field; small systems extrapolated; the mapping from amplitude noise to speed noise is a worst-case reading.
