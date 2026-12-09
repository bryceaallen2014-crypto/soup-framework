# vNNN: <short title> (pre-registration)

**Problem:** <id from problems/open_problems.yaml>  **Connection(s):** <C-ids, if any>

## Brainstorm summary (METHOD.md step 1b)
- Constraints the answer must meet: <list>
- Past failures on this problem and their causes: <wrong mechanism / parameter / protocol / missing ingredient>
- Literature check: <what is already known; C-ids>
- Candidates considered (with kill-test estimates): <list; why this one was chosen>
- Why a simulation is needed (METHOD.md 'When simulation is the right tool'): <which criterion>
- Pre-mortem: if this fails, we learn <...>

## Kill test (done before this registration)
- Estimate: <one-line back-of-envelope result>
- Factor from target: <e.g. 3x too small>
- Why it earned a simulation: <one line>

## Variant count (register several variants together as one sweep when possible)
- Variants of this idea already tried (earlier registrations): <n>
- Variant budget for this round: <default 3>
- This is variant <k> of <budget>.

## Model
<exact model, parameters, sizes, random seeds, code file names>

## Predictions and pass/fail rules
- P1: <quantity> within <range> -> pass
- P2: ...
- Overall verdict rule: <e.g. pass if P1 and P2 pass>

## What happens next
- If pass: <next step; which grade or status changes>
- If fail: <next variant, or stop and return to the sketch if the budget is spent>

## If it fails: pause and analyse (filled in after the result; METHOD.md 'Pause on every failure')
- Diagnosis:
- Possible fixes (with kill-test estimates):
- Questions for the user:
- Decision (fix / park / drop):

## Known risks and caveats
<anything that could make a pass misleading>
