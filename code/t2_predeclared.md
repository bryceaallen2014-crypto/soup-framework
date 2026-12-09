# T2: one bit of shared information = one unit of throat — entanglement equals the narrowest cut — pre-declared (2026-12-08)
Bridge, storage half (Ryu-Takayanagi in tensor-network form): if the 3D geometry is a projection of the 2D sea's
information, the entanglement (in bits) between any boundary region and the rest should equal the size of the narrowest
"throat" (fewest links) separating them inside the network.
Network (exact, numpy): 4 copies of the 6-ball perfectly entangled block built from the [[5,1,3]] code (6-qubit absolutely
maximally entangled state). A centre block joins three outer blocks by one link each (legs 0, 2, 4); the centre's legs
1, 3, 5 and each outer block's other 5 legs are boundary balls -> 18 boundary balls in planar (circular) order.
Measure: for EVERY contiguous arc of boundary balls (length 1..17, all starting points), the entanglement entropy S (bits)
of the boundary state vs the minimum cut (number of links/legs, networkx max-flow) separating that arc from the rest.
T2a: S <= min cut for every arc (the throat bounds the information; must hold).
T2b: S = min cut (|diff| < 1e-6) for >= 90% of arcs. Report any arcs where they differ.
Expected: T2a PASS; T2b PASS (perfect blocks in a tree are the standard exact-RT case). This tests the storage-to-geometry
correspondence in a toy network; it does not show the soup's sea is built from such blocks.
