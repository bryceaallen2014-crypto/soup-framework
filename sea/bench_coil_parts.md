# Parts list - asymmetric pulsed coil array (approximate, 2026 hobby prices; check before buying)
| Item | Spec | Qty | Approx. cost |
|---|---|---|---|
| Enamelled copper (magnet) wire | 26-28 AWG, ~50 m | 1 spool | $10-15 |
| Coil formers | 3D-printed PLA/PETG or acrylic tube, 2-3 cm dia | 8 | ~$5 |
| Dielectric rail | acrylic strip 12-15 cm x 2 cm, 3 mm | 1 | $5 |
| Microcontroller | Arduino Nano / ATtiny85 / RP2040-Zero | 1 | $5-10 |
| Low-side MOSFETs | logic-level N-channel, e.g. IRLZ44N or AO3400 (SMD) | 8 | $5 |
| Flyback diodes | 1N4148 (small coils) or 1N5819 Schottky | 8 | $2 |
| Gate resistors | 100-220 ohm | 8 | $1 |
| Battery | 2S LiPo 7.4 V, 300-500 mAh, with a protection board | 1 | $10-15 |
| Fuse / current limit | 1-2 A polyfuse | 1 | $1 |
| Power resistor (config D) | 5-10 W, value to match coil-bank power | 1 | $2 |
| Aluminium box | small tin or project box, lid grounded to battery negative | 1 | $5-10 |
| Aluminium plate (config A) | thin sheet ~10 x 2 cm, on PTFE slide | 1 | $3 |
| Temperature logger | DS18B20 or thermistor on the MCU | 1 | $2 |
| Balance | 120 g / 0.1 mg analytical (best) or 50 g / 1 mg jewelry scale (cheap, ~10x less sensitive) | 1 | $25-400 |
| Draft shield | clear plastic box over the balance | 1 | $10 |
Coil target: ~60-80 turns each, ~1-2 ohm; pulse current <= 1 A; duty <= 20%; sequencing 1-100 kHz step rate.
Safety: low voltage only (7.4 V); flyback diode on every coil; fuse in series with the battery; LiPo charged with a proper
charger and never left unattended; no Tesla coils, HV capacitors or RF amplifiers.
