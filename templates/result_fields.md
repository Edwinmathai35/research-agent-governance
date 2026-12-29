# Result object field guide
Start with result.json and populate only applicable fields. Empty lists need explicit non-applicability reasons where required. All records must correspond to actual evidence.

- method_decisions: decision_id, question_link, choice, rationale, expected_outcomes (including null/adverse), alternatives, assumptions, limitations, validation_test, evidence_ref, approval_status.
- claims: claim_id, exact_claim, objective_link, source_or_result_ref, source_version, source_locator, qualification, support_level (direct, qualified_indirect, qualified_inference or explicit unsupported/contradictory), verification_status, access_status (full_text_checked, verified_result, abstract_only, access_blocked or unverified).
- anti_drift_checks: id 1–6, outcome, evidence (for not_applicable, substantive reason).
- issues: issue_id, severity (critical/major/minor), description, owner, corrective_action, acceptance_test, escalation, deadline, status (open/blocked/in_progress/closed); if closed add closure_evidence and verified_by.
- independent_review: record_ref, reviewer_id (IR or RA, distinct from author), identity, date, disposition, coverage, independence_confirmed. Name the actual separate reviewer/assignment and review limitations.
- human_acceptance: record_ref, approver, scope, date when required.
- human_comprehension: record_ref, investigator, date, method_rationale, assumptions, interpretation, boundaries. Must record actual investigator teach-back; never invent responses.
- For a source_reconciliation task, no scientific claims or method decisions may be submitted. Use artifacts for the inventory and gaps. G0 remains blocked until verified records are available.

Task and result must retain the same objective ID, source version reference, exact question, synthetic label and task SHA-256 fingerprint. The prompt command inserts them. For approved work modes, the task must also include a genuine pre_execution_comprehension record with the same shape as human_comprehension.
