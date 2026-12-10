# The Gyre framework

> **Name (10 Dec 2026):** formerly the "soup framework"; renamed **Gyre** after the medium's defining property, twist (light is its twist, particles its knots, 0.209 deg its rotation). Historical files (pre-registrations, registry entries, file names such as `soup_predictions_SHA256.txt`) keep the old name, because their hashes and IDs are fixed.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24990868.svg)](https://doi.org/10.5281/zenodo.24990868)

A speculative, openly tested model of physics by **Bryce Allen** (developed with Claude, Anthropic): the vacuum as a light-like
medium, particles as knots in it, and a 2D information sea projected into a 3D bubble (possibly a universe inside a black hole).
The long-term aim is to explain *why* the Standard Model works, from a larger picture.

> **Read this first.** Everything here is a **framework claim**, tested inside the model. A "passed" test means *the model
> did this when tested exactly as pre-registered*. It does **not** mean the claim is true of nature. Established physics
> (the Standard Model and general relativity) remains the reference; where a result merely re-derives known physics inside
> the model, the registry says so.

## How the work is done

- **Pre-registration.** Before any test is computed, its predictions and pass/fail rules are written to a `*_predeclared.md`
  file and its SHA-256 hash is appended to `code/soup_predictions_SHA256.txt`.
- **Everything is recorded,** failures, bugs, post-hoc choices and look-elsewhere caveats included (see `code/README_HANDOFF.md`).
- **Automated checks** (GitHub Actions, `tests/`) confirm on every change that no pre-registration file has been altered
  and that key results still reproduce from scratch.

## What's here

| Path | Contents |
|---|---|
| `claims/registry.yaml` | One entry per tested claim (v131-v172 so far): statement, result, pre-registration file, hash, summary |
| `claims/build_registry.py` | Rebuilds the registry from the hash list |
| `problems/open_problems.yaml` | The wide sketch: every open problem, status, dependencies, kill test, rank and variant count |
| `LAYER_MODEL.md` | Draft rules of the 2D layer (bits, lattice, neighbour gates, tick, temperature) |
| `CORE_MODEL.md` | The core 3D model (fields, energy terms, scales), decided on paper before further simulations |
| `PRINCIPLES.md` | Framework decisions made by the user, dated |
| `METHOD.md`, `templates/` | The standard workflow and the pre-registration template |
| `connections/registry.yaml` | Where established theories point the same way, graded 1-4 (analogy to tested prediction), with sources and where the gyre touches each |
| `code/` | All simulation code, pre-registrations, results and the running log `README_HANDOFF.md` |
| `tests/` | Integrity and rerun checks |

Result labels: `passed`, `failed`, `partial`, `target` (a derived requirement, not a prediction), `superseded`.

## Status in one paragraph (v172, December 8, 2026)

In a toy 2D model, a code-like information layer (a grid of reversible gates) gives quantized energy levels with spin-1/2
(v143); particles steered by the layer settle into the Born rule (v145); the layer must be linear or it would allow
faster-than-light signalling (v146); and at large scales it behaves as a superfluid with h/m swirl quanta (v150).
The matter-antimatter amount is **open**: it has been narrowed from about 100,000x off to a bracket around the observed value,
but the best result (v172) came after several geometry choices and is weak evidence. The one published prediction,
cosmic birefringence beta = +alpha/2 = +0.209 deg, is in the Zenodo record.

## Citation and archive

- **This repository (code, pre-registrations, claims registry):** https://doi.org/10.5281/zenodo.24990868
- **Papers (framework paper and birefringence prediction, all versions):** https://doi.org/10.5281/zenodo.24957763

See `CITATION.cff`.

## Contributing

See `CONTRIBUTING.md`. In short: anyone (or any AI) may **propose** a claim; it is **accepted** only with code, a
pre-registration hashed before the result, and passing automated checks.

## Licences

Code: MIT (`LICENSE`). Text, documents and figures: CC BY 4.0 (`LICENSE-text.md`).
