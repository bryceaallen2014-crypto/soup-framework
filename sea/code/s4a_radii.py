"""SEA-T1 s4a_radii: mass radius vs charge radius (pre-registered in sea/s4a_radii_predeclared.md).
Inputs are published fit parameters; uncertainties propagated by Monte Carlo (independent Gaussians)."""
import numpy as np
rng = np.random.default_rng(1); N = 200000; hc2 = 0.1973269804**2  # (GeV fm)^2
g = lambda m, s: rng.normal(m, s, N)
def summ(x): return f"{np.mean(x):.3f} +/- {np.std(x):.3f}"

# Proton, lattice QCD (Hackett, Pefkou, Shanahan PRL 132, 251904), dipole fits, Table III / Table I
ag, Lg, aq, Lq = g(.501,.027), g(1.262,.018), g(.510,.025), g(1.477,.044)
A0 = ag + aq; dA = 2*(ag/Lg**2 + aq/Lq**2)            # dipole: F' (0) = 2 alpha / Lambda^2
rA_p = np.sqrt(6*dA/A0*hc2)
D0 = g(-3.87, .97); M = 0.93827
rE_p = np.sqrt((6*dA/A0 - 3*D0/(2*M**2))*hc2)        # Breit-frame energy radius (secondary)
# Pion, lattice QCD (Hackett, Oare, Pefkou, Shanahan PRD 108, 114504), monopole fits, m_pi ~ 170 MeV
ag, Lg, aq, Lq = g(.546,.018), g(1.129,.041), g(.481,.015), g(1.262,.037)
A0 = ag + aq; dA = ag/Lg**2 + aq/Lq**2                 # monopole: F'(0) = alpha / Lambda^2
rA_pi = np.sqrt(6*dA/A0*hc2)
Dpi = g(-.900,.070); mpi = 0.170
rE2_pi = (6*dA/A0 - 3*(A0+Dpi)/(2*mpi**2))*hc2         # Breit energy radius^2 (secondary; ill-defined for light pion)
print("proton r_A lattice   ", summ(rA_p), "fm   | charge 0.8409 +/- 0.0004 (CODATA 2018)")
print("proton r_E lattice   ", summ(rE_p), "fm   (secondary, incl. D-term)")
print("pion   r_A lattice   ", summ(rA_pi), "fm   | charge 0.659 +/- 0.004 (PDG)")
print("pion   r_E^2 lattice ", summ(rE2_pi), "fm^2 (secondary; negative => Breit picture breaks down)")
# Null: meson dominance r = sqrt(6) hbar c / m (monopole)
for name, m in [("rho(775) -> charge", .775), ("f2(1275) -> mass", 1.2754)]:
    print(f"null {name:20s} {np.sqrt(6*hc2)/m:.3f} fm")
# Nuclei
Rp_pt = np.sqrt(5.501**2 - 0.8409**2 + (126/82)*0.1161)  # point-proton radius: R_ch^2 = R_p^2 + r_p^2 + (N/Z) r_n^2, r_n^2 = -0.1161 fm^2
skin = g(.283,.071); Rn = Rp_pt + skin
Rm = np.sqrt((82*Rp_pt**2 + 126*Rn**2)/208)
print(f"208Pb matter {summ(Rm)} fm vs charge 5.501; excess {summ(Rm-5.501)} -> {np.mean(Rm-5.501)/np.std(Rm):.1f} sigma")
