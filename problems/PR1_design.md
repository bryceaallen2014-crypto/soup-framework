# PR1 build design: the soup strand breakup simulation (started 2026-12-09 00:40)

Registered prediction: code/pinchrule_predeclared.md (hash 16335c3b...). Nothing has been run.

## What the build must decide BEFORE any run (an amendment, hashed, before the first run)
The registration says "the soup twist field on a 3D grid; a long straight strand one grain thick carrying twist". Building
it shows three choices that the registration left open. Each changes the answer, so each must be fixed in advance.

1. **Which field.** In 1D the soup's knots are kinks of one angle theta. In 3D a single angle only makes walls (sheets),
   not strands. The soup's 3D knots are Hopf-type textures of a 3-component unit field (earlier compat step: pi3(S^2)).
   Choice: unit 3-vector n, vacuum n = z, couplings K (links) and U (easy axis) taken over from the chain (K/U = 20.46).
2. **What keeps a strand from shrinking.** Rayleigh-Plateau needs something conserved per length (a liquid's volume).
   A tube of the other vacuum has no such quantity and would collapse inward instead of beading. In the soup the
   conserved quantity is the twist (linking) carried along the strand; with twist, the right analogue is the "sausage"
   instability of a twisted flux tube (the plasma Z-pinch, m = 0 mode), which also beads at a few radii.
3. **What stops textures collapsing to a point (Derrick's theorem).** In 3D, gradient + potential energies alone let any
   texture shrink to nothing; Hopf-type knots need a fourth-order (Faddeev-Skyrme) term, a NEW coupling. At one-grain
   thickness the grid itself acts as the stop, which makes the result depend on lattice details. Options:
   (a) add the Faddeev-Skyrme term with its strength fixed from an existing soup number (none identified yet);
   (b) use the lattice cutoff only (no new parameter; result is lattice-dominated at one-grain thickness);
   (c) test thicker strands (3-5 grains) where the continuum applies, and extrapolate the spacing/thickness ratio.

## Feasibility
Grid ~48 x 48 x 192 (0.44 M sites, 3 components), gradient-flow plus damped dynamics in numpy: minutes per run.

## Proposed decisions (to be confirmed by the user, then hashed as an amendment before running)
Field = unit 3-vector with chain couplings; conserved quantity = twist along the strand; collapse stop = option (c)
(thicknesses 3, 4, 5 grains, no new parameter), Q1 scored on the extrapolated ratio. Variant budget 3.

## User proposal (2026-12-09 00:33): strands are 2D-to-3D throats, i.e. local horizons (paper analysis)
- **Collapse stop (choice 3) solved without a new parameter:** a horizon carries one bit per (2 l_P)^2 of area (area law),
  so a throat cannot be thinner than one bit: the one-grain thickness is a physical floor, not a lattice artefact.
- **Warning from black-hole physics:** a horizon's area cannot decrease (Hawking's area theorem), and beads have 20.7% less
  surface than the thread they came from. So pinch-off is forbidden unless ~21% of the strand's bits leave. Under
  PRINCIPLES.md 2 (translation happens on horizons) those bits return to the 2D layer: consistent, and no bulk splash.
- **Conserved quantity (choice 2):** the strand's 3D content (what came through the throat) plays the role of a liquid's
  volume; the surface (bits) is what pinch-off reduces, with the excess returned to 2D.
- **Consequence for PR1:** if strands are horizon tubes with conserved 3D content and surface tension, the 4.507 spacing
  follows from textbook fluid physics automatically; a field simulation would only confirm it. The real open question
  moves to theory: does a horizon throat in the soup conserve its 3D content and have surface tension? If yes, the
  hypercharge coupling follows as alpha_Y^-1 = 4 pi x (pi / 0.697) = 56.64 (vs 56.85 target; target itself uncertain).
- Proposed: adopt "strands are local horizons" as principle 7 (user decision) and re-scope PR1 to a paper derivation of
  (i) conserved 3D content and (ii) surface tension for a horizon throat, registered before deriving.

## Checks of the horizon-throat route (2026-12-09 00:50; literature/paper, unscored: not blind, I read the sources first)
Question: if strands are horizons, do they (i) conserve 3D content, (ii) have surface tension, and (iii) bead at the
fluid spacing 4.507 x thickness that the coincidence needs?
- (i) PASS. In the established membrane analogy (Cardoso & Dias 2006, hep-th/0602017) a black string's conserved mass
  plays the role of the fluid's volume.
- (ii) PASS. The same paper treats the horizon via the first law dM = T dA with T an effective surface tension
  (for a black hole T = 1/32 pi M); Gregory-Laflamme beading of black strings is the horizon version of Rayleigh-Plateau.
- (iii) FAIL for the precise number. Their comparison of threshold wavenumbers k_c R0 (fluid vs true horizon) starts at
  D = 4 (sphere cross-section): fluid 1.41 vs horizon 0.876, a 61% difference; agreement becomes good only in many
  dimensions (D = 49: 6.78 vs 6.72). The soup strand has a circular cross-section in 3D space (D = 3), which is not
  covered and corresponds to a black string in 4D spacetime, where the standard black-string family does not exist.
  The paper also ignores the horizon's viscosity (eta/s = 1/4 pi; Camps, Emparan, Haddad 2010), which shifts the
  fastest-growing wavelength further.
- Result: a true horizon strand would not reproduce the inviscid-fluid 4.507 to anything like 0.36%. The horizon picture
  and the pinch-off coincidence are in tension.
### Pause and analyse
- Diagnosis: wrong mechanism for the precise number (horizon beading is not fluid beading at low dimension).
- Possible fixes:
  1. Strands are fluid-like throats (conserved content + tension) but NOT gravitational horizons: the coincidence survives,
     and its test returns to a soup simulation (PR1 as designed, thicker strands extrapolated).
  2. Strands are horizons (principle 7): compute horizon-strand beading for a circular cross-section from the soup's
     own throat physics; expect a different number, so the coincidence is dropped.
  3. Drop the coincidence now; keep principle 7 as a qualitative picture (one-bit floor, bits returned to 2D on pinch-off).
- Question for the user: adopt principle 7 (horizon strands, coincidence likely lost) or treat strands as fluid-like throats?
- Decision (user, 00:41): fix 1. Strands are liquid-like throats (PRINCIPLES.md 7). Amendment hashed: code/pinchrule_amendment.md.

## User (2026-12-09 01:04): not beading at all; aerosolization from something more solid
Picture: a single large knot; as the bubble expands, smaller knots shoot off it, like small vortices spinning away from a
large one. (Paper notes, unscored.)
- Real analogues: vortex shedding behind an obstacle (von Karman street); a stretched quantum vortex ring breaking into
  a cascade of smaller rings after reconnections (superfluid helium; e.g. Kursa, Bajer and Lipniacki 2011).
- Consequences:
  1. Daughter size would be set by the shedding/cascade physics (core size, Kelvin waves), not by thread pinch-off, so
     the 4.507 coincidence loses its mechanism in this picture.
  2. Topology: each shedding must conserve the total twist (helicity is approximately conserved in reconnections), so the
     parent must carry the twist of everything it sheds: a "mother knot" holding the universe's total, close to the
     earlier marble/flash picture.
  3. A cascade naturally produces a range of sizes (masses), a possible handle on generations and mass ratios.
- Look-elsewhere warning: once we hunt for a process with a ratio near 4.5 we will find several (pinch-off 4.51;
  vortex-street spacing ~1/Strouhal ~ 4.7-5). Any such match counts only if registered blind.
- Common blocker (also for PR1 and R1): every 3D picture needs knots that do not collapse (Derrick). The soup has no
  stabilizing ingredient yet. This is now the first thing to settle for any 3D work.

## Decision (user, 01:12): PR1 closed; coincidence set aside; shedding picture added as A1; 3D stabilizer S3D is top priority.
