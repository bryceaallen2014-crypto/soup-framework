# Threshold scale for aerosolising the bulk with high-frequency coils (23 Dec 2026)
Reference coil: 10 turns, 1 cm radius, 2 cm long (L ~ 2 uH). Current I = B l/(mu0 N); voltage at 1 MHz V = 2 pi f L I.
Agitation = (B/Bc)^2, Bc = 4.41e9 T. Pair rate (Schwinger) at an electric peak E = cB in a STANDING wave:
Gamma = (eE)^2/(4 pi^3 hbar^2 c) exp(-pi Ec/E), Ec = 1.32e18 V/m.
| Rung | B (T) | Current | Voltage @1 MHz | Pressure on coil | Field energy | Agitation | What happens |
|---|---|---|---|---|---|---|---|
| R0 our rig | 0.04 | 64 A | 790 V | 640 Pa | 4 mJ | 8e-23 | nothing measurable |
| R1 MRI-class | 3 | 4.8 kA | 59 kV | 3.6 MPa | 22 J | 5e-19 | nothing new |
| R2 | 11 | 17.5 kA | 0.22 MV | 48 MPa | 0.3 kJ | 6e-18 | printed PETG/epoxy frame bursts |
| R3 steady record | 45 | 72 kA | 0.89 MV | 0.8 GPa | 5 kJ | 1e-16 | reinforced copper limit; vacuum birefringence ~1e-20 (undetected) |
| R4 pulsed record | 100 | 0.16 MA | 2 MV | 4 GPa | 25 kJ | 5e-16 | millisecond pulses |
| R5 destructive record | 1,200 | 1.9 MA | 24 MV | 570 GPa | 3.6 MJ | 7e-14 | coil destroyed in ~40 us |
| R6 atoms crushed | 2.35e5 | 370 MA | 4.6 GV | 2e16 Pa | 1.4e11 J (~33 t TNT) | 3e-9 | beyond any material; atoms squeezed into needles |
| Pair onset | 1.3e8 | 2e11 A | 2.5e12 V | 7e21 Pa | 3e17 J (~80 Mt) | 8e-4 | E = 0.03 Ec: 1 pair per cm^3 per s |
| Pair flood | 4.3e8 | 7e11 A | 8.5e12 V | 7e22 Pa | 3e18 J (~0.7 Gt) | 1e-2 | E = 0.1 Ec: ~1e7 pairs per um^3 per fs |
| R7 magnetar | 1e9 | 1.6e12 A | 2e13 V | 4e23 Pa | 2.5e18 J... | 0.05 | magnetar surfaces (pure B there: no pairs from B alone) |
| R8 critical | 4.4e9 | 7e12 A | 8.7e13 V (8e17 V at 10 GHz) | 7.7e24 Pa | 4.9e19 J (~12 Gt TNT) | 1 | vacuum fully aerosolised; drive power ~6e30 W (~15,000 Suns) |
High-frequency conditions: (1) the coil must RADIATE (size ~ wavelength; ~10 GHz for 1 cm) or the induced electric field is only
r omega B/2 (at 1 MHz, ~3e4 x B V/m - critical would need ~4e13 T); (2) a STANDING wave or two counter-propagating waves - a single
travelling wave makes no pairs (both field invariants vanish); (3) radio-to-microwave frequencies give packets far below mc^2, so
they do not lower the threshold: dynamical assistance needs X-ray to gamma frequencies (the E144/LUXE route).
Conclusion: on the field road, aerosolisation of massive bands begins at E ~ 0.03 Ec (B ~ 1e8 T): ~1e5 x beyond the destructive
record and ~1e13 x beyond material strength in pressure. The energy-per-particle road (gamma rays, accelerators) is the practical one.
