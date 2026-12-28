# Results

`codex-gpt-6.3-astra.json` holds all 126 answers from `wording_test.py`, run on December 27, 2026 in Codex CLI 0.180.0 on GPT-6.3 Astra at low effort. Every answer came from its own session.

```
Model gpt-6.3-astra, effort low, codex-cli 0.180.0. Personal instructions present: no.

Runs that passed the rule for the term:

- Bottom line up front: vague 3/3, term 3/3
- Nominalization: vague 3/3, term 3/3
- Guard clause: vague 3/3, term 3/3
- Characterization test: vague 0/3, characterization 3/3, snapshot 3/3
- Idempotent: vague 3/3, term 3/3
- Minimal diff: vague 0/3, term 3/3
- Shift left: vague 3/3, term 3/3
- Boundary value: vague 3/3, term 3/3
- Optimistic locking: vague 3/3, term 3/3
- Dry run: vague 3/3, term 3/3
- Stop condition: vague 3/3, term 3/3
- Balanced problem set: vague 0/3, term 3/3
- Cohort analysis: vague 3/3, term 3/3
- Tidy data: vague 3/3, term 3/3
- Takeaway title: vague 3/3, term 3/3
- Small multiples: vague 3/3, term 3/3
- Direct labels: vague 3/3, term 3/3
- Action title: vague 3/3, term 3/3
- Retrieval practice: vague 0/3, term 3/3
- Notice and cure period: vague 3/3 (covers a breach that can't be cured: 0/3), term 3/3 (covers a breach that can't be cured: 0/3), term_and_goal 3/3 (covers a breach that can't be cured: 0/3)

The term passed more often than the vague request on 4 of 20 finished tasks: Characterization test, Minimal diff, Balanced problem set, Retrieval practice.
```

**One correction.** The first version of the rule for a breach that can't be cured counted one clause that only gives extra time to cure. The rule was fixed and the summary now says 0 of 3. No answer was changed.
