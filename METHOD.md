# Method: sketch wide, narrow with a budget

This is the standard workflow for every piece of work in the soup framework. It exists to move quickly without
going down the wrong rabbit holes, and to keep every result honest.

## The cycle

1. **Sketch wide.** Before any deep work, the whole landscape is kept up to date in two maps:
   `problems/open_problems.yaml` (what is unsolved and what depends on what) and `connections/registry.yaml`
   (where established theories point the same way). New ideas go onto a map first, not straight into a simulation.
1b. **Brainstorm on paper (required before any simulation).** Work through, in order, and write the answers into the
   problem's entry or a short `problems/<id>_brainstorm.md`:
   - **Constraints first.** List what any answer must satisfy (observed values, conservation laws, known theorems,
     results already in the claims registry). Candidates are judged against this list, not against hope.
   - **Diagnose past failures.** For each earlier failed test on this problem, label the cause: *wrong mechanism*,
     *wrong parameter value*, *measurement or protocol flaw*, or *missing ingredient*. Repeated "missing ingredient"
     labels mean the next step is to find the ingredient on paper, not to run another variant.
   - **Check the literature.** Look in `connections/registry.yaml` and published work: has someone already solved or
     ruled out this mechanism?
   - **List all candidates at once.** Write every candidate mechanism side by side before testing any of them, each with
     its kill-test estimate (step 2). This replaces testing ideas one at a time as they occur.
   - **Derive before computing.** Find the scaling law or estimate on paper. A simulation should check a derived
     prediction, not search for one.
   - **Pre-mortem.** For the chosen candidate, write what a failure would teach us. If the answer is "nothing new",
     do not run it.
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

## Scale check before every run (added 2026-12-09 after v178-v180)

Before any simulation, write a one-paragraph scale estimate: the sizes the model will settle at (balance of its terms)
and the grid resolution needed (>= 10 points across the smallest feature). If the estimate predicts the outcome, do not run.
The simulation grid is a numerical device, not the soup's grains (CORE_MODEL.md section 1).

## When simulation is the right tool

Simulate only when at least one of these holds; otherwise solve it on paper:
- the behaviour is **collective or emergent** (many interacting parts; no closed-form answer exists);
- the system is **strongly nonlinear or chaotic**, so estimates cannot be trusted;
- a **derived prediction** needs checking against the full model;
- the question is **whether something forms at all** (knots, vortices, phases) rather than how big it is.

When several variants are genuinely needed, register them **together as one sweep** with the decision rule fixed in
advance (for example "the matter amount must land within 3x of the target for at least the central geometry"), rather
than as separate tests one after another. One sweep = one registration, and the look-elsewhere count is built in.

## Pause on every failure

Every FAIL (registered test or paper kill test) gets a **Pause and analyse** section before the next steps, and work on
that problem does not move on until the section is filled in:
1. **Diagnosis:** wrong mechanism, wrong parameter, measurement or protocol flaw, or missing ingredient.
2. **Possible fixes:** two to four candidates, each with a one-line kill-test estimate and a note if it would be tuning.
3. **User input:** open questions or framework choices that need the user's decision.
4. **Decision:** fix now (which one, with budget), park (with the condition that would revive it), or drop.
Failures that are already explained by a later result say so and link it.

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

Working updates start with a one-line status: what changed, what is next. Every resolution (a test result, a paper
kill test, a decision) ends with a **numbered list of next steps** drawn from `problems/open_problems.yaml`, so work is
completed as a whole rather than left as loose threads. Before the next steps comes a **"To finish this thread"**
section: the specific items that must be done to close the current line of work (with a clear done-condition), so a
thread is completed or deliberately parked before something new is started. Explanations are given in simple terms first,
technical detail second.

Every update then ends with **"What would you like to do next?"** and numbered options that fit the state:
- **after a failure:** try a listed fix, pause to brainstorm more fixes, park the problem, or drop it;
- **after a resolution inside an open thread:** continue to the next item of the thread, or park the thread;
- **after a thread is complete:** choose the next thread from the map (highest-ranked first), or do housekeeping.

Order of every update: status line, results, pause and analyse (if anything failed), to finish this thread, next steps,
then the question with options.
