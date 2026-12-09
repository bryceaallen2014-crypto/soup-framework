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
