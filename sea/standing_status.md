# Status log for sea/standing_predictions.md (SHA-256 3fc2aad3..., commit 436649d)

## Check 1 - 13 Dec 2026 (17:35 CT), after pushing
| item | today's data | status |
|---|---|---|
| SEA-P1a no proton decay | Super-Kamiokande I-IV: tau/B(p -> e+ pi0) > 2.4e34 yr, p -> mu+ pi0 > 1.6e34 yr (90% CL; PRD 102, 112011, 2020). No signal. | ALIVE (prediction 1e43-1e48 yr) |
| SEA-P1b Dirac / no 0nubb | KamLAND-Zen complete dataset: T1/2(136Xe) > 3.8e26 yr (90% CL; PRL Dec 2025); m_bb < 28-122 meV. No signal. | ALIVE |
| SEA-P2 transverse-only GWs | LVK GWTC-4.0 tests of GR (Mar 2026, 91 events): no evidence for non-GR polarisation modes. | ALIVE |
| SEA-P3 no phase-transition GW background | Pulsar timing arrays see a nanohertz background; fully consistent with supermassive-black-hole binaries; some analyses prefer a ~GeV first-order transition at 2-3 sigma (Winkler-Freese 2024), others find no decisive preference (2025). | ALIVE, AT RISK (watch PTA spectra; kill needs > 5 sigma) |
| SEA-P4 electron Higgs grip = SM | Upper bound only, kappa_e < ~240 (ECFA 2025). Untested until FCC-ee (~1.3-1.6x reach). | ALIVE (untested) |
| SEA-W1 constant dark energy | DESI DR2 + CMB + SNe prefer evolving dark energy at 2.8-4.2 sigma (2025). | WATCH, under pressure |

## Addendum 13 Dec 2026 (19:25 CT) - new standing kill line from SEA-T6 (sea/signrule_predeclared.md, commit 38e7360)
SEA-P5 (F-kick): the CMB polarisation rotation is POSITIVE (clockwise, Planck/ACT convention), tied to matter winning.
KILL: beta < 0 at > 5 sigma. Today: ACT+Planck joint +0.277 +- 0.057 deg - ALIVE (postdiction).

## Addendum 13 Dec 2026 (20:12 CT) - SEA-P6 from SEA-T7 (sea/nukoide_predeclared.md, commit 6965732)
SEA-P6: neutrinos in NORMAL ordering with sum = 0.0593 +- 0.0002 eV (lightest ~0.36 meV, m_beta ~8.9 meV).
KILL: inverted ordering established at > 5 sigma, OR a cosmology-independent sum inconsistent with 0.0593 eV at > 5 sigma, OR a
LambdaCDM-robust upper limit below 0.0587 eV (which would also exclude every normal-ordering spectrum). Today: ALIVE.

## Addendum 14 Dec 2026 (18:36 CT) - SEA-P7 from S15 (sea/vacuumweight_predeclared.md)
SEA-P7: a held vacuum-energy difference weighs normally, kappa_vac = 1 (Archimedes, INFN). Kill: kappa_vac ~ 0, excluded from 1 at
>= 5 sigma. Not distinctive (standard expectation identical). Status: PENDING (no result published).

## Addendum 14 Dec 2026 (18:50 CT) - W1 RETIRED, replaced by SEA-W2 (from S16, CONFIRMED 18:50)
SEA-W1 (constant dark energy) is RETIRED: S16 says the leftover wanders. The original W1 text stays unchanged in
standing_predictions.md (hashed). It was a watch, not a kill line, and it was already under pressure (DESI DR2 + CMB + SNe 2.8-4.2
sigma for evolving dark energy) - recorded honestly as a change of picture, not as a pass.
SEA-W2 (watch): dark energy WANDERS over cosmic time - mean zero over long times, size ~ the critical density at each epoch, sign
can change - and is the SAME across the sky (no direction dependence; CMB isotropy). Watch, not a kill line, until the order-one
amplitude is fixed from the picture. Would strain W2: a dark energy shown to be exactly constant to high precision over a wide
redshift range, or dark energy that differs by direction on the sky.

## Addendum 14 Dec 2026 (19:30 CT) - SEA-P8 and SEA-W3 from S17 (sea/blackhole_predeclared.md)
SEA-P8: no Hawking evaporation into our bubble (kill: >= 5 sigma primordial-hole final burst or Hawking radiation from a real
hole). Status: ALIVE (no burst detected in searches to date; no real-hole Hawking radiation detected).
SEA-W3 (watch): black holes vanish at random, mass-independent, silently, mean time >> 10 Gyr. Status: WATCH (no vanishing seen).

## Addendum 14 Dec 2026 (19:53 CT) - SEA-W4 from S17a (sea/pbhdm_predeclared.md)
SEA-W4 (watch): a large share of dark matter is primordial black holes, most plausibly below ~1e17 g. Status: WATCH (no
primordial-hole detection; dark matter unidentified).

## Addendum 14 Dec 2026 (21:25 CT) - SEA-W5 from S14b/S14c (sea/strange_predeclared.md)
SEA-W5 (watch): strange quark matter is the true ground state; formed only in stars and mergers (no primordial nuggets). Status:
WATCH (HESS J1731-347 candidate contested; no confirmed strangelet).

## Addendum 15 Dec 2026 (21:58 CT) - SEA-P9 and SEA-T11 from S24 (sea/restframe_predeclared.md, commit 01f4a27)
SEA-P9: any preferred-frame (Lorentz-violating) effect, if found, has the CMB rest frame as its frame. Kill: such an effect at
>= 5 sigma in a frame inconsistent with the CMB frame at >= 5 sigma. Status: ALIVE (none detected).
SEA-T11 (disclosed non-blind): grain at 0.477 E_Pl. Linear: FAIL (LHAASO GRB 221009A, x21). Quadratic: PASS. Leakage: OPEN.

## Addendum 15 Dec 2026 (22:45 CT) - SEA-T11 rerun, SEA-T12, SEA-P10 (sea/throatcheck_predeclared.md, commit 82ad347)
SEA-T11 rerun after fix (a) (mirror/CPT-symmetric calm condensate, post-hoc) and S25: SURVIVES conditionally.
SEA-T12 (blind): order-one quadratic violation at the grain FAILS for flavour-dependent neutrinos (IceCube 2022), superluminal
hadrons and subluminal photons (Auger 2022); PASSES for flavour-universal superluminal neutrinos. Pending user decision.
SEA-P10: Higgs standoff = Standard Model amount (isotope shifts, light-fermion Higgs couplings). Status: ALIVE.

## Addendum 19 Dec 2026 (00:25 CT) - SEA-T13 (sea/scfriction_predeclared.md, commit d1661a2)
SEA-T13 (abrupt electronic-friction drop at Tc, tied to coherence onset): FAIL - Nb non-contact friction (Kisiel et al. 2011)
follows the gradual BCS decay; the abrupt N2/Pb drop (1998) was non-blind and is disputed. See sea/scfriction_result.md.

## Addendum 19 Dec 2026 (00:40 CT) - SEA-W6 (sea/ledger_predeclared.md)
Watch SEA-W6: in repeated-contact charging experiments, the more-contacted, negatively charging sample also shows higher
friction in >= 70% of pairs (kill <= 55%). Status: WATCH (no data yet). Consistent with standard contact mechanics; not distinctive.

## Addendum 21 Dec 2026 (22:15 CT) - SEA-P11 registered as a RIVAL to SEA-P6 (sea/s47b_predictions_2026-12-21.md, SHA-256 c22219fe6b91f1e0d568546359adcff850da9d23cbb45888be2a757eacb78f46)
SEA-P11: dark energy set by the lightest neutrino: normal ordering, m_1 = 2.2-3.3 meV, sum 0.061-0.063 eV, Dirac. SEA-P6 (sum
0.0593 +- 0.0002 eV, m_1 ~0.36 meV) is NOT retired: the two are competing neutrino routes; data decide. SEA-P1b (Dirac) stands.
Status: ALIVE (DESI DR2 + CMB < 0.0642 eV); 2026 DESI update < 0.0565 eV pressures all normal-ordering spectra.

## Addendum 22 Dec 2026 (18:05 CT) - SEA-P12 registered (sea/s38_predictions_2026-12-22.md, SHA-256 3d68d95eab5e4340f8c5936bd45baff96e7171a5fedef376eedce2e28f167d9d)
SEA-P12: couplings meet at the grain (1/alpha_U 32-33) with a colour octet, a weak-triplet scalar and a vector-like quark doublet
at 2.5-20 TeV, plus a leptoquark at 1e8-7e8 GeV; detector-stable octet. Status: ALIVE (LHC limits ~2-2.5 TeV).

## Addendum 25 Dec 2026 (23:36 CT) - SEA-P6 preferred over SEA-P11 (S58, user decision 23:35)
S58 (folded thread, PROPOSED) requires every colourless particle to balance at Q = 2/3, which is SEA-P6 (sum 0.0593 +- 0.0002 eV, lightest ~0.36
meV). SEA-P11 (sum 0.061-0.063 eV) is now NOT the framework's preferred route; its registered text is unchanged and it is not retired by data.
Consequence: S47a/S47b (size of dark energy from the lightest neutrino) lose their support; the size of dark energy is open again.
Testability: the sums differ by only ~2-4 meV, beyond near-term cosmology. Shared risk: the 2026 DESI update (< 0.0565 eV) noted above.

## Addendum 26 Dec 2026 (00:01 CT) - SEA-P6 and SEA-P11 back on equal footing (user decision 25 Dec 23:59)
S59 (PROPOSED: neutrinos do not circulate) removes the S58 reason for SEA-P6. The 23:36 preference is withdrawn; both stay registered rivals.
S11 / SEA-T7 remain the original basis of SEA-P6.

## Addendum 26 Dec 2026 (00:05 CT) - SEA-P13 registered (sea/s59_predictions_2026-12-26.md, SHA-256 7bfdb70e743ee966a45e6ced4f5aac2880e4946419fb4a34233feeecd2df0438)
SEA-P13: frozen diagonal ripple -> delta_CP 90/270 deg, sin^2 theta23 0.500, sin^2 theta12 0.318. Status: ALIVE but under pressure (theta12 2.3
sigma, theta23 1.8 sigma off). First decider: JUNO's theta12 (expected final precision ~0.5%).

## Addendum 26 Dec 2026 (23:25 CT) - SEA-P12 RETIRED by the user (23:21); SEA-P14 and SEA-P15 registered
SEA-P12 is WITHDRAWN BY US, not killed by data; its registered file and hash are unchanged. Reasons: (1) its single colour octet has a Majorana-type mass and with the leptoquark makes neutrinos slightly Majorana, which
the picture now forbids (S66b, S68); (2) after a burst at >= 1e13 GeV its lepton-number-changing reactions would erase the matter (sea/balloon_brainstorm.md). Cost, stated plainly: this removes the framework's
most testable collider prediction before it was tested. If a detector-stable colour octet is ever found, the present picture is wrong and P12 was right to be made.
NO REPLACEMENT is registered. Forces meeting at the grain still needs extra particles; candidates with a paired octet exist (sea/octetpartner_result.md) but each has an adjustable mass. S38 (band ghosts) and S61 lose P12's support.
SEA-P14 (reionisation share 0.30, range 0.25-0.34): ALIVE, no data. SEA-P15 (no neutron-antineutron oscillation): ALIVE.
File sea/s10f_s68_predictions_2026-12-26.md, SHA-256 21019e967ba15112f35796523b19cb7d6ba43ce42b032ce691ea7b341ce20e4a
