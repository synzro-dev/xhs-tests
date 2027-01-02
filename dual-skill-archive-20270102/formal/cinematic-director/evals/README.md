# Evaluation suite

Run these cases as prompts to Muse after installing the Skill. The purpose is to verify behavior, not to assert that video generation itself is deterministic.

## Run
1. Ask Muse to load the Skill.
2. Provide one case from `test-cases.md`.
3. Check the output against `expected-behavior.json`.
4. Record pass/fail and evidence.
5. Add a regression case whenever a real production failure recurs.

No case may modify locked production files.
