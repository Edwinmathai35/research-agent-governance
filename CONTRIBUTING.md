# Contributing

Thank you for helping improve human-led and evidence-grounded research workflows.

1. Open an issue describing the failure mode, affected role or gate, expected behavior and a minimal **synthetic** example. Do not include confidential or unpublished research records.
2. Make focused changes to the relevant profile, template, validator or documentation. Avoid altering shared semantics without a compatibility note and migration plan.
3. Add regression tests for every new deterministic rule. Include tests for both permitted and rejected records. Run:
   python3 -m unittest discover -s tests -v
4. For role changes, explain why the new instruction is scientifically useful, what assumptions it introduces, how it affects human approval responsibilities, and what failure modes remain.
5. For example changes, use simulated or openly licensed public material with provenance and licensing documented; avoid inventing real approvals or citations.
6. Submit a pull request with the problem, rationale, changed artifacts, reproducible checks, limitations and backward-compatibility impact.

A successful automated test run is not scientific validation. Research methods/protocol proposals require domain expertise, empirical evidence and, where applicable, genuine human review. The project does not accept material that encourages fabricated findings, hiding unfavorable evidence, unsafe experimentation or unauthorized disclosure.

By submitting material for inclusion, confirm you have the rights to contribute it under the project license. Keep discussion respectful, constructive, evidence-focused and mindful of research participants and collaborators. See SECURITY.md for reporting sensitive issues.
