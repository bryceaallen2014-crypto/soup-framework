# DIP1: the dip landscape - particles as settled dips, gravity as dips merging (user, 12-13 Dec 2026)

Folded in from the 12-13 Dec conversation (after v344). Interpretation layer over Gyre's existing results; each item is mapped to
established physics and to Gyre's tests, with its status. Nothing here is a new pre-registered result yet.

## The picture (user's words, condensed)
- A one-particle "soup" (the 2D sea seen in 3D) with no properties of its own. Energy plus the right frequency (harmonics) grows a
  dip; above the creation threshold the "ball" rolls over a hill into an identical dip and stays: a stable particle (a knot seen
  side-on). Harmonics are the shared language of 2D and 3D; energy belongs to both (+/-).
- Each knot has a creation cost (how high you must push) and a barrier (what keeps it from falling back) - separately.
- Dips attract one another in proportion to their depth (total energy); a uniform sea attracts nothing. Gravity is a 2D-sea process.
- Opposite dips meet, merge into one knot-free fading dip and unravel into ripples (annihilation; positronium).
- Shallow knot-free dips can merge into a condensate: one calm shared state, a single-state boundary in conflict with the sea.
- The flash: a nucleation point in the 2D sea, a sharp focused impulse of harmonics that rang every note at once.

## Mapping to established physics and Gyre
| item | established physics | Gyre status |
|---|---|---|
| ball between identical dips | topological soliton (kink -> knot); sphaleron hops make matter | knots = Gyre's baryons (CORE_MODEL V2); fission costs energy (v334) |
| three identical dips | Z3 landscape: domain walls, Y-junctions | ledger cells are three-state (C22); native Z3 parafermions (v320) |
| creation cost vs barrier | pair threshold 2mc^2 vs lifetime | masses inputs; knot topology protects (proton > 1e34 yr) |
| dips attract by depth | GR: all energy gravitates (MICROSCOPE 1e-15); Jacobson 1995, Verlinde 2010 | Gyre gravity = causal-order geometry, EP built in (v302, v323) |
| uniform sea does not attract | cosmological-constant problem framing | uniform boundary tension pushes (dark energy, v313); size input (v335) |
| sub-threshold dips | vacuum polarization, Casimir | quantum rules on the ledger (v146) |
| annihilation, fading dip | e+e- -> 2 gamma; positronium 0.1-140 ns | knot + antiknot = zero twist, can unwind |
| condensate of dips | BEC, superfluid He, Cooper pairs; Meissner boundary; Abrikosov vortices | not yet in Gyre |
| dark matter as condensate | fuzzy dark matter, m ~ 1e-22 eV (squeezed: m > ~2e-21 eV) | dark matter an input (v315) |
| flash as harmonic impulse | inflation -> preheating (parametric resonance) | snowglobe nucleation (v248); inflation consistent (v295) |
| harmonics as 2D-3D language | AdS/CFT: bulk mass <-> boundary scaling dimension | HC1 sponge horizon (v336-v344) |

## Consistency check done here (arithmetic, not a pre-registered test)
Three identical dips at the ledger scale would, if the dip choice were made separately in different places after the flash, leave a
network of domain walls (Kibble-Zurek). Stable walls must have tension below ~(1 MeV)^3 (Zel'dovich-Kobzarev-Okun; CMB isotropy);
grain-scale walls, ~(6e18 GeV)^3, exceed it by ~1e65. So in Gyre ONE dip must have been chosen across our whole bubble before or at
nucleation. The snowglobe origin - a bubble nucleated from one point (v248) - does exactly that. Consequence (structural, standard):
no cosmic Z3 domain walls; none are seen.

## Candidate predictions (none yet sharp; each needs a test before it counts)
1. Dark matter wave-like (condensate of shallow knot-free dips): solitonic galaxy cores and suppressed small-scale structure, boson
   mass in the allowed window (~2e-21 eV and up). Gyre does not fix the mass, so this is a stance, not a number.
2. A preheating flash leaves a high-frequency gravitational-wave background (MHz-GHz) with resonance peaks. Generic to preheating;
   Gyre would need to fix the frequency to make it its own.
3. Gravity universality from ledger displacement: if dips attract through the 2D sea, the attraction must follow total energy for
   any internal mix (MICROSCOPE 1e-15) and fall as 1/r^2. A toy test can fail here.
4. Pattern of stable objects in a three-dip ledger landscape (walls, Y-junctions, closed knots): does it match three families, or the
   proton's Y-shaped flux tube? Structural; a test can fail.

## Proposed tests (to pre-register before running)
- DIP1-T1 (cheap): three-dip (Z3) landscape toy - list the stable defects and their energy ratios; compare with Y-junction and
  family counts.
- DIP1-T2 (moderate): attraction between energy dips via ledger displacement - universality and 1/r^2.
- DIP1-T3 (literature + arithmetic): condensate dark matter in Gyre - which mass, if any, Gyre's scales single out.

## Result v345 (code/z3dips_predeclared.md; code/z3dips.py, z3dips.json): PARTIAL
2D toy field with three identical dips (Gyre's three-state ledger read as a landscape), relaxed by gradient flow.
- D1 FAIL: a bubble of one dip inside another shrinks to nothing (area 4765 -> 0 by t 210); a three-dip junction and its mirror
  annihilate (energy 384 -> 0.02). No stable closed particle.
- D2 FAIL: two species up to symmetry - one wall type (all wall tensions equal, 2.1149) and one junction type (winding +1 / -1 =
  particle / antiparticle). Not three families.
- D3 PASS (generic, flagged in advance): three walls meet at a stable Y, angles 117.5-123.1 deg.
## Pause and analyse
Diagnosis: with only three separate dips, any closed object has a wall around it, and walls cost energy per length, so the object
shrinks (Derrick's theorem in landscape form). The "ball settles in an identical dip and stays" particle needs a CONTINUOUS family of
equally good dips - a ring or a sphere of minima - so the transition can wrap into a knot that cannot shrink away. Gyre's knots
already use exactly that (a sphere of directions, Hopf charge).
Possible fixes: (a) let each ledger cell carry a continuous direction plus the three-state choice (ring of dips broken to three
only weakly) - gives strings with Y-junctions, close to QCD-like pictures; (b) keep the three-state ledger as horizon counting only
(its present role) and leave particles to the continuous knot field.
Decision: recorded PARTIAL. The three-state ledger as a landscape gives walls and Y-junctions, not particles or families.

## Result v346 (code/dipgrav_predeclared.md; code/dipgrav.py, dipgrav.json): FAIL as pre-registered - the ledger must count energy
Titanium vs platinum (the MICROSCOPE pair; free fall equal to ~1.5e-15). If a dip's pull were set by:
| what it counts | Eotvos parameter | verdict |
|---|---|---|
| total energy (rest + binding + motion) | 0 | passes (by construction) |
| knots (protons + neutrons) | 9.0e-4 | 11.8 orders too big |
| all constituents (knots + electrons) | 4.2e-2 | 13.4 orders too big |
| information (entropy) | 1.0 | 14.8 orders too big |
Process note: criteria and hash were written before the run; the script ran in the same command, before the commit was pushed.
## Pause and analyse
Diagnosis: platinum holds less binding energy per nucleon than titanium, so per unit mass it has slightly more knots; any rule that
counts knots, particles or bits makes them fall differently by ~0.1% or more. Experiment says they fall the same to 1e-15.
Fix: none needed - the dip picture simply has to say "depth = total energy". That is exactly general relativity's rule, and Gyre's
causal-order gravity already satisfies it (v323). The ledger may still keep the BOOKS (area-law bits on screens, 1/r^2), but what
it books must be energy.
Decision: recorded FAIL for the natural counting rules; the dip picture is constrained to energy-weighted dips.

## Result v347 (code/dmmass_predeclared.md; code/dmmass.py, dmmass.json): FAIL
Window for wave-like (condensate) dark matter: 2e-21 - 1e-19 eV. Gyre's own scales: horizon 1.4e-33 eV (12 orders too light),
dark-energy 2.2e-3 eV (16 too heavy), smoothing ends 2e12-1.7e14 eV, ledger cell 5.8e27 eV. No pair mean lands in the window either;
nearest, sqrt(horizon x dark-energy) = 1.8e-18 eV, misses by 1.25 orders.
## Pause and analyse
Diagnosis: the window sits between Gyre's natural scales with nothing pointing at it; condensate dark matter would need its own
mass input, exactly like the Higgs value and the other masses.
Decision: dark matter stays an input. DIP1 closes as tests go: the dip picture is a consistent interpretation (particles need a
continuous family of dips; dips attract by total energy) that adds no new number.
