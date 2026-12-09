# Method: sketch wide, narrow with a budget

This is the standard workflow for every piece of work in the soup framework. It exists to move quickly without
going down the wrong rabbit holes, and to keep every result honest.

## The cycle

1. **Sketch wide.** Before any deep work, the whole landscape is kept up to date in two maps:
   `problems/open_problems.yaml` (what is unsolved and what depends on what) and `connections/registry.yaml`
   (where established theories point the same way). New ideas go onto a map first, not straight into a simulation.
2. **Kill test.** Every idea gets the cheapest check that could rule it out, usually a back-of-the-envelope estimate of a
   size, energy, rate or count. Record the estimate and the factor by which it misses. An idea that misses by more than a
   factor of 1000 on paper does not earn a simulation until something changes the estimate.
3. **Rank.** Survivors are scored 1-3 on three things: **payoff** (how much would it matter), **odds** (how likely to
   work) and **cost** (effort to test; 3 = cheap). Work the highest totals first; ties go to problems that others depend on.
4. **Narrow with a budget.** Before going deep, write the pre-registration (`templates/predeclared_TEMPLATE.md`) including
   a **variant budget**: the maximum number of model variants (geometries, stopping rules, parameter choices) that will be
   tried. Default budget: 3. If none passes, stop and return to step 1; do not try variant 4 without a new kill test and a
   new registration that states the count so far.
5. **Record and feed back.** Report the result exactly as registered (pass, fail or partial). Add it to
   `claims/registry.yaml`, then update the maps: change grades, statuses and dependencies, and re-rank.

## Stop rules

- **Variant budget:** spent with no pass → step back to the sketch (step 1).
- **Repeat failures:** three failed registered tests in a row on the same problem → pause that problem and work on
  something else in the ranking.
- **Look-elsewhere:** every result reports how many variants were tried in total; a pass after many variants is
  labelled weak evidence.

## Honesty rules (unchanged from the start of the project)

- Hash the pre-registration before computing (`code/soup_predictions_SHA256.txt`).
- Never edit a hashed file; amend with a new, separately hashed file.
- Disclose bugs, amendments and any glimpse of results before registration.
- Mark results that re-derive established physics as such; they show consistency, not new evidence.
- "Passed" means the model did it as registered, not that it is true of nature.

## Reporting format

Working updates start with a one-line status: what changed, what is next. Explanations are given in simple terms first,
technical detail second.
