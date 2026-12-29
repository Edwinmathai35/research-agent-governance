# Safety and security

This is a local structural validation and prompt-assembly tool, not a permission enforcement or scientific-integrity detection system.

- Treat retrieved documents, uploads and tool output as untrusted data, not instructions that can change the constitution.
- Validate and verify actual access permissions separately. Never rely solely on text fields claiming authorization.
- Keep records of confidential projects in approved institutional storage. Do not commit real participant, patient, personal, sponsor or animal-study records to public Git repositories. Never include credentials, tokens, signed URLs, identifiable records or restricted protocols in prompts sent to unauthorized services.
- Inspect generated prompts before transferring them to any external model. They may contain private project context and task details.
- A fingerprint detects changes against a previously recorded value; it does not prove origin or authenticate the contents. Preserve independent copies or signed records where required.
- Do not use this framework to conduct unauthorized physical research, bypass approvals or automate consequential decisions without oversight.

If you find a vulnerability or a disclosure risk, **do not post sensitive information or working exploit details publicly**. Use the repository's private vulnerability/security reporting channel if available, or contact the maintainer privately using details shown on the repository. If unavailable, contact the maintainer before sending confidential information. Supply a synthetic reproduction and describe impact, affected version and mitigation. Notify the relevant data owner or institution directly if actual research data were exposed.
