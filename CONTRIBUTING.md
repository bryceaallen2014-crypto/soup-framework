# Contributing claims

The rule: **propose freely, accept only with evidence.**

1. **Pre-register.** Write `code/<name>_predeclared.md` with the exact model, parameters, predictions and pass/fail thresholds,
   *before* running anything. Append its SHA-256 to `code/soup_predictions_SHA256.txt` in the same commit.
2. **Run and record.** Add the script and its results. Report the outcome as registered, pass or fail. Disclose any bug fix,
   amendment, glimpse of the result before registration, or number of variants tried (look-elsewhere).
3. **Register the claim.** Add an entry to the list in `claims/build_registry.py` and rebuild `claims/registry.yaml`.
4. **Open a pull request.** Automated checks must pass (pre-registration hashes unchanged; key results reproduce).
   A maintainer reviews before merging.

Never edit a pre-registration file after its hash is recorded; write a new, separately hashed amendment instead.
Corrections and retractions are added as new entries; nothing is silently deleted.

AI agents are welcome to contribute under the same rules, and must say they are AI-generated in the pull request.
