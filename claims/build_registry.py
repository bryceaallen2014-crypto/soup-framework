"""Builds claims/registry.yaml from the list below + hashes in code/soup_predictions_SHA256.txt. Run from repo root."""
H={}
for line in open('code/soup_predictions_SHA256.txt'):
    p=line.split()
    if len(p)>=2: H[p[-1]]=p[0]
C=[
("v131","Self-made guide wave (droplet-type wake) quantizes orbits","failed","wake_predeclared.md","P2 failed: no half-wavelength plateaus; long memory gives disordered orbits."),
("v131b","Radius pile-up follow-up","failed","wake2_predeclared.md","One broad peak; no levels."),
("v132","Continuous pushes and memory sweep","failed","wake3_predeclared.md","Registered plateau rule found no ladder; steps seen unscored."),
("v133","Replication of the step ladder","failed","wake4_predeclared.md","Near miss: memory 15 on ladder 74% vs 36% control; memory 10 short."),
("v134","Theory-derived orbit ladder vs simulation","passed","ladder_predeclared.md","Knots land on the theory-predicted ladder 74%/66% vs 16%/29% control."),
("v135","Background jiggle removes start-dependence","failed","noise_predeclared.md","Orbits wobble around rungs; multistability not supported."),
("v136","de Broglie wavelength (instantaneous speed)","failed","db_predeclared.md","2 of 4: Bohr-like signature when knots land, but speed jitter keeps most off the ladder."),
("v137","de Broglie wavelength from smoothed speed","passed","dbs_predeclared.md","Speed-independent angular-momentum ladder (steps pi*hbar/m, not Bohr's hbar/m; wording corrected)."),
("v138","Sea-derived (Klein-Gordon) wake","failed","kg_predeclared.md","Knots stall; theory: de Broglie smoothing automatic, step ~8.5x Bohr."),
("v139","Frictionless knot, causal sea wake: ground orbit","superseded","inert_predeclared.md","Passed as registered, but the ground orbit is destroyed once time dilation is included (v140)."),
("v140","Clock time dilation destroys the v139 ground orbit","passed","dilate_predeclared.md","Theory confirmed: no ground orbit or ladder with dilation."),
("v141","Self-consistent sea + knot","failed","field_predeclared.md","Every knot radiates and spirals inward (classical collapse)."),
("v142","Zero-point jiggle (SED-type)","failed","zpf_predeclared.md","Runaway heating; <R^2> ~1e10 vs 20."),
("v143","2D layer as reversible gate network in a bowl","partial","qwalk_predeclared.md","hbar*omega ladder, zero-point energy and ground size within 1% (pass); degeneracy 2,4,6 vs registered 1,2,3 (spin-1/2 forgotten)."),
("v144b","Knot readout from the gate layer (site level)","failed","readout_predeclared.md","Relaxation blocked by checkerboard parity classes (lattice artefact); first run had a disclosed bug."),
("v145","Block-level readout: Born-rule relaxation","passed","block_predeclared.md","Wrong-start knots relax to |psi|^2: TV 0.86 -> 0.019; size within 1.1%."),
("v146","No-signalling forces a linear layer","passed","linear_predeclared.md","Linear layer: no signal (4e-16); any nonlinearity signals."),
("v147","Gate layer as superfluid: circulation in h/m packets","failed","vortex_predeclared.md","Extra spin current; spinor superfluid behaviour."),
("v148","Spinor superfluid, out of sample","failed","spinor_predeclared.md","Close: h/m packet 6/8, spin law 4/8."),
("v149","Large packets: which mass sets the swirl?","failed","spinor2_predeclared.md","Packet constant but off; traced to state preparation."),
("v150","Band-projected vortices carry h/m_eff","passed","spinor3_predeclared.md","Within 0.04-0.84% at all sizes and radii."),
("v151","Required washout strength for the matter amount","target","washout_predeclared.md","Code check passed; knots must tie/untie ~27,000x faster than expansion (~2.6e13 GeV)."),
("v152","Torsion-bounce marble sets the knot scale","failed","bounce_predeclared.md","Inflation ends at 4.2e18 GeV, 1.6e5x too hot (start amended before result, disclosed)."),
("v153","Inherited matter excess survives inflation","failed","inherit_predeclared.md","Diluted by 1e77; only a late crossing could survive."),
("v154","Condensing sea: expulsion and lock-in","partial","meissner_predeclared.md","2/4: no expulsion; net twist trapped as whole knots."),
("v155","Kibble-Zurek count at half-condensation","failed","kz2_predeclared.md","Protocol flaw (noise trigger; box too small)."),
("v156","Only what fits translates (code subspace)","partial","fit_predeclared.md","Toy mechanism passes exactly; soup knot size gives 6e-8, between targets."),
("v157","Sea's immune response to a fractional intruder","failed","screen_predeclared.md","Rounds up; incomplete compensation."),
("v158","Wall stretch needed for the matter amount","target","wall_predeclared.md","~18% uniform stretch (1D barrier curve)."),
("v159","Self-balancing bubble filling","target","feedback_predeclared.md","Tearing stretch ~25-28% needed."),
("v160","Gravity cohesion sets the tearing stretch","passed","cohesion_predeclared.md","2.9-5.3x too much; glimpse before registering disclosed; many caveats."),
("v161","Cold test with derived relaxation","superseded","cold_predeclared.md","1.4x too little in 1D; undercut by the 3D check (v162)."),
("v162","3D embedding of the knot barrier","failed","threeD_predeclared.md","157x too little."),
("v163","Crossing in the 2D transition layer","failed","layer_predeclared.md","15x too little."),
("v164","Tidal (spaghettification) stretching","partial","tidal_predeclared.md","5.5x too much; uses an inconsistent stopping point."),
("v165","One-grain thickness limit on strands","failed","grain_predeclared.md","743x too much."),
("v166","Release of a stretched strand (knot formation)","passed","release_predeclared.md","Knot forms almost instantly (t=0.6 vs 23); energy as predicted; no unwinding."),
("v167","Formation splash as neutrino-like radiation","superseded","neff_predeclared.md","Delta N_eff ~0.08 under M = T_f; replaced by v170."),
("v168","Headfirst dive release","failed","dive_predeclared.md","Splash direction opposite to the prediction (slow entry 96% behind)."),
("v169","Two-lattice pinning","partial","pin_predeclared.md","Locking real but a devil's staircase; no unique sqrt(3/2) stop."),
("v170","N_eff with the model's own knot mass","failed","neff2_predeclared.md","Delta N_eff ~6, excluded; splash must re-thermalise."),
("v171","Knot clock versus stretch","failed","clock_predeclared.md","No internal mode; de Broglie clock changes 0.8% with stretch."),
("v172","Boundary layer as a balloon skin","passed","skin_predeclared.md","Matter 2.2x too little; weak evidence (7th geometry variant)."),
("v173","Gravity as two linear fields; knots source both equally","failed","gravity2f_predeclared.md","Two-field rule reproduces Newton, beta=gamma=1, 0.986 factor (reverse-engineered GR). Virial test failed as registered (1.3%, 3.2% vs <1%); post-hoc: mismatch = 0.27 (grain/width)^2, ~1e-45 for real particles (tolerance too tight for a 4.5-grain toy knot)."),
("v174","Moving and bound knots source gravity correctly (equal falling)","passed","equalsource_predeclared.md","Bound breather (13.4% binding): stress/energy -0.14% (needs <1%); moving knot v=0.5c: stress/energy 0.2531 (0.25 predicted), width 0.862 vs 1/gamma 0.866. Rest-knot offset 0.31% matches the v173 graininess law."),
("v175","Release splash when a knot leaves the stretched skin (B1 independent check)","partial","skinrelease_predeclared.md","Splash 8.23% of rest energy (Derrick estimate 8.3%, disclosed before running): inside the 6-9.7% band. With the skin chain's own 4.1 knots/photon the splash dilutes matter 5.7x (v172 2.2x low -> 12.5x low, outside factor 10); with 2.47 (v115) 4.1x (-> 9.0x low)."),
("v176","Pinch-off from the skin: bulk vs boundary share of released energy","partial","pinchoff_predeclared.md","Registered pinch-off time 0.32: bulk 7.41%, boundary only 0.55% (the skin's higher gap reflects radiation into the bulk). Matter 11.7x low at 4.1 knots/photon. Post-hoc: bulk share falls below 6% for pinch-off slower than ~1.3 knot-crossing times (5.3% at 1.5, 1.7% at 3, 0.3% at 5)."),
("v177","Pinch-off at the bubble's expansion rate (B1 variant 3 of 3)","passed","pinchoff3_predeclared.md","User rule: pinch-off time = ln(1.5)/H = 2.51 knot crossing times. Bulk share 2.74% (< 6%). Not blind (v176 scan) and 3rd variant: weak. Matter after dilution: 6.3x too little (4.1 knots/photon), 4.8x (2.47)."),
("v178","Does a twisted soup strand bead up at the Rayleigh-Plateau spacing? (PR1, variant 1 of 3)","failed","pinchrule_predeclared.md","Twisted unit-vector tubes (thickness 3, 4, 5 grains, chain couplings, no new term) do not bead: all collapse and unwind (excess energy 36,852-46,808 -> ~1). Nothing in the field stops collapse (Derrick); amendments pinchrule_amendment.md and pinchrule_amendment2.md hashed before code/run."),
("v179","The soup's own light holds a 3D knot open (S3D check, variant 1 of 3)","failed","knot/s3d_predeclared.md","Rule: light/stiffness ratio set so the knot's rms radius equals the chain width 4.52 grains (c4/c2 = 10.42). On the grain lattice the knot unwinds (Hopf charge -> 0) with or without the gap; validation also unwound. Post-hoc (unscored): at rms 9 grains with the gap it still unwound. Knots a few grains wide are too coarse for the grid to protect their topology; the starting texture was also under-resolved (charge -0.74)."),
("v180","The soup's light holds a well-resolved 3D knot open (S3D variant 2 of 3)","failed","knot/s3d2_predeclared.md","Pure-model size 16 grains on 65^3 with the gap: start charge 0.976, but the gap squeezes the knot (rms 19 -> 10.5 -> 7) and it unwinds by step 500 (charge 0.001). Stopped at step 1750 after unwinding (disclosed; outcome fixed). With the gap, the balance light vs gap gives a size ~(c4 c2/U)^(1/4) ~ 6 grains: the gap, not the light, sets the knot size."),
("v181","Does the 2D layer (spin 1, honeycomb, half-swap exchange, grain-scale horizon temperature) produce the size hierarchy? (R4)","failed","hierarchy_predeclared.md","Correlation length ~1e6 grains (band 1e5.3-1e6.8) vs 1e18.8-1e22.1 needed: exponent 2 pi rho_s/T = 15.2 vs ~43-52. The layer is about 3.5x too floppy relative to its temperature. Spin 1 chosen after a glimpse (flagged)."),
("v182","Layer hierarchy at the knot-setting temperature (R4 variant 2 of 3)","failed","hierarchy2_predeclared.md","T = T_set = 3.9e17 GeV (T/E_grain = 0.064, chosen after v181; flagged): exponent 37.8, xi ~ 1e15.9 grains (band 1e14.2-1e17.6) vs 1e18.8-1e22.1 needed. Closer (about 1,000x short at the centre, ~20x at the band edge) but still a FAIL."),
("v183","Derive the 2/3 weight: knot size from 2D-to-3D bit counting (R4 fix 1, paper)","partial","r4_derive23_predeclared.md","L^3 = a^2 R follows from saturating bulk cells <= screen bits (one new rule, published as Ng-van Dam holographic foam, C15); no fitted number. Number 1.7e20 known beforehand so not evidence. Predicts a lasting accelerating future with finite final horizon. Weak PASS for the form."),
("v184","One shell twist for both light rotation and matter excess (paper)","failed","twist_size_predeclared.md","Handed-medium mapping off by ~23 orders and frequency-dependent (disfavoured ~2.8 sigma by Planck); geometric mapping off by 8e6. Post hoc beta^4 ~ eta coincidence flagged, not evidence."),
("v185","Derive the power linking twist to matter excess (paper, variant 2)","failed","twist_power_predeclared.md","Mirror symmetry (antiparticle = mirror knot) requires an odd power; beta^4 is even so excluded. Odd powers miss: beta^3 185x high, beta^5 230x low."),
("v186","Knotted threads from colliding shell waves (simulation, 8-wavelength box)","failed","knotcount_predeclared.md","0 knots among 437 closed loops (A fail); median loop radius 0.36 wavelengths (B pass); no handedness signal in writhe at eps = +-1 (C fail). Box too small: knotting lives in long loops that wrap."),
("v187","Bigger box: knots and Hopf-type linking from colliding shell waves (variant 2)","failed","knotcount2_predeclared.md","1 trefoil among ~4,700 closed loops (eps=+1 only; A fail); linking shows no sign flip with twist (C fail). Linear colliding waves make knots rarely, unbiased, not self-holding. Shell-wave candidate parked."),
("v188","R4 target audit: electron size and counting-rule density (paper)","partial","r4_audit_predeclared.md","T1 FAIL: LEP electron radius < 2.8e-19 m (L/a < 10^15.9) excludes Compton-size electron knots (10^22.1); R4 target corrected to the proton (10^19.4). T2 PASS marginal: c = 0.15 fits proton radius; max density 1.7e45/m^3 vs neutron-star cores 1.3e45. T3: c at edge of order one."),
("v189","Spin-1/2 with three-state grains (paper + literature)","passed","spinhalf_predeclared.md","Hopf solitons can be quantised as fermions for odd Q (Krusch-Speight 2006); honeycomb sublattices give Dirac structure regardless of grain spin. Allowed, not forced: fermion choice and S^2 (not nematic) phase are conditions."),
("v190","Fifth-force check of the weak 3D gap window (paper)","failed","gapwindow_predeclared.md","Natural-strength knot ripples (~2e39 x gravity) excluded at every range except ~1 fm, where they are pion exchange; S^2 has 2 ripple modes vs 3 pions. Points to S^3 Skyrme baryons (C16) and QCD running for the hierarchy (C17), alpha_s ~ 1/49 at grain scale."),
("v191","Electron core as an electroweak-scale Skyrme-like soliton (paper)","failed","ewcore_predeclared.md","Scale v/f_pi = 2645: size 2.2-3.2e-19 m vs LEP 2.8e-19 (marginal); first excitation 775 GeV vs ~5.6 TeV excited-lepton limits (fail). Needs Skyrme coupling ~1.9x QCD-like (fitted)."),
("v192","Electron as an elementary Dirac field from the layer (candidate C, paper)","failed","electronC_predeclared.md","Passes size, spin, no excitations, g-2; charge equality and mass only borrowed. Fails on dimension: honeycomb modes are 2+1D two-component; no stated map to 3+1D particles. Leptons treated as ordinary fields (principle 1); new framework problem D1."),
("v193","D1: map from the 2D layer to 3+1D particles (paper + literature)","partial","d1_predeclared.md","AdS4/CFT3 holographic fermions do the 2+1D->3+1D spinor count (PARTIAL: no de Sitter dictionary); domain-wall reverse FAIL; honeycomb trigonal warping would give first-order Lorentz violation eta ~0.1-1 vs Crab ~1e-5, so any map must suppress it. Adopted: layer supplies counting, not particles; v143/v145/v146 re-read as consistent, not derived."),
("v194","Maximum knot density vs neutron-star cores (check of v188 prediction)","passed","nsdensity_predeclared.md","Limit 10.5 n0 vs heaviest-star central density 5.53 (+1.07 -1.24) n0 (Golomb et al. 2024): pass with 1.6x margin. Not sharp: cell side = diameter would give 1.3 n0 (ruled out); the O(1) factor c must be derived. Data seen before pre-registration (disclosed); prediction fixed in v188."),
("v195","Does acceleration last forever? Counting-rule screen vs DESI dark energy (paper + numerics)","partial","acceleration_predeclared.md","DESI DR2+CMB+DESY5 CPL extrapolated: acceleration ends at a ~ 1.39, horizon unbounded; constant w=-0.75 also has no fixed final horizon. Counting rule needs w -> -1 exactly; DESI trend points away (tension, not a kill: extrapolation)."),
("v196","Derive the counting prefactor c from the soup bit count (paper)","failed","cderive_predeclared.md","Natural factors give c = 0.69 (cells 2.4-3.9 fm, 3-5x the proton) and max density 0.11 n0, below ordinary nuclei. c = 0.15 needs ~0.01 nat per cell. Counting rule = order-of-magnitude coincidence, not a packing limit; density prediction withdrawn; R4 rests on QCD running."),
]
KNOWN={"v143":"quantum walks are known to reproduce the Dirac equation","v146":"Gisin 1990 / Polchinski 1991 theorem"}
out=["# Claims registry, v131-v172. Older results (v1-v130): see code/README_HANDOFF.md (migration pending).",
"# result: passed | failed | partial | target (a derived requirement, not a prediction) | superseded",
"# Every entry is a FRAMEWORK claim tested inside the soup model. 'passed' means the model did this when tested",
"# exactly as pre-registered; it is NOT a claim about nature. 'reproduces_known_physics' marks results that",
"# re-derive established physics inside the model.",
"claims:"]
miss=[]
for cid,title,res,f,summ in C:
    h=H.get(f) or H.get(f.split("/")[-1])
    if h is None: miss.append(cid); h="MISSING"
    out+=[f"  - id: {cid}",f"    title: \"{title}\"",f"    result: {res}",f"    preregistration: code/{f}",f"    sha256: {h}",f"    summary: \"{summ}\""]
    if cid in KNOWN: out.append(f"    reproduces_known_physics: \"{KNOWN[cid]}\"")
open('claims/registry.yaml','w').write("\n".join(out)+"\n")
print('entries',len(C),'missing hashes',miss)
