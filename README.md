# Research Agent Governance
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25768894.svg)](https://doi.org/10.5281/zenodo.25768894)
**Version 1.0.0 | Project creator and maintainer: [Edwin Mathai](https://github.com/Edwinmathai35)**

A transparent, model-agnostic framework for using coordinated AI agents in academic and applied research **without letting the research question, methods, evidence or scientific conclusions drift**.

The framework provides nine reusable specialist profiles, a common research constitution, versioned task and result packets, structured decision and evidence ledgers, and a lightweight local validator. It is designed for human-led research in which investigators understand, approve and defend consequential scientific decisions.

**This repository is not a research paper generator, an autonomous background service, a scientific-validation engine, or an AI detector.** It does not grant ethical, clinical, institutional, animal-care or biosafety approval. A validator pass only means the submitted record has the required structure. Human investigators and qualified independent reviewers must verify actual evidence, safety, permission, methods and conclusions.

## Why this exists

AI-assisted research can be persuasive while remaining logically disconnected. This framework targets six recurring integrity failures:

| Failure | Required safeguard |
|---|---|
| Methods chosen without rationale | Question-linked method justification, alternatives, assumptions and validation criteria |
| Unexplained symbols or abbreviations | Notation register, definitions and units |
| Tables and figures disconnected from prose | Outcome and result traceability |
| Repeated or misplaced limitations | Consolidated limitations register and local qualifications |
| Analysis answers a different question | Frozen scope, question, objective version and task fingerprint |
| Citations imply more than evidence supports | Claim-level evidence ledger and qualification |

The idea is **human-led, evidence-grounded, auditable scientific work**, not cosmetic removal of AI fingerprints.

## Architecture

| Agent | Responsibility | Output |
|---|---|---|
| RD | Research Director | Scope, objective and hypothesis register |
| LI | Literature Intelligence | Search log and claim–evidence ledger |
| ED | Experimental Design | Design options, rationale and validation plan |
| LM | Research Methods & Measurement | Method register and quality-control/gap review |
| SA | Statistical Analysis | Prespecified analysis plan and reproducible analysis package |
| SW | Scientific Writing | Evidence-grounded draft and text/figure crosswalk |
| IR | Independent Reviewer | Actionable adversarial review |
| RA | Research Auditor | Traceability, reproducibility and gate decisions |
| PM | Project Manager | Closed-loop task and dependency register |

A human investigator and coordinating assistant assign bounded work. Use relevant specialists, then a distinct reviewer/auditor. Separate roles do not themselves guarantee independence: the reviewer must actually check underlying evidence and artifacts, and investigators must record genuine approvals and teach-back.

## Quickstart

Requirements: Python 3.11–3.13 (supported CI matrix), standard library only. No paid API, external model, internet connection or package installation is required for the validator. This repository does not invoke or install AI models; the generated prompt can be used with an authorized tool or human/AI research team.

Clone the public repository and run the local checks:

```sh
git clone https://github.com/Edwinmathai35/research-agent-governance.git
cd research-agent-governance
```

From the repository root:

```sh
python3 -m unittest discover -s tests -v
python3 governance.py check-task examples/bootstrap_task.json
python3 governance.py prompt examples/bootstrap_task.json
python3 examples/run_demo.py --output-dir demo-output
python3 governance.py check-result demo-output/demo_task.json demo-output/demo_result.json
```

The demo uses fabricated measurements and generates a **synthetic** result ready for review. The test suite uses simulated reviewer records only to exercise acceptance rules. Neither constitutes scientific proof or a real review or approval.

### Use it on your own project

1. Read [AGENTS.md](AGENTS.md) and the [project context template](PROJECT_BASELINE.md).
2. Copy the context template to project_context.local.md (ignored by Git) and fill in only authorized, verified project details. Keep sensitive material in approved storage, not a public repository. Provide restricted material only to an authorized local/connected model, if permitted.
3. Copy [templates/task.json](templates/task.json) to a private location and complete it from current approved records. Define an exact question, objective ID/version, allowed inputs, scope limits, deliverable, owner, deadline and acceptance tests.
4. Run the validator and assemble role instructions:

```sh
python3 governance.py check-task /path/to/private/task.json
python3 governance.py prompt /path/to/private/task.json --context project_context.local.md > /path/to/private/agent_prompt.md
```

5. Give the assembled prompt and necessary authorized sources to the role. Use the returned result packet and relevant [templates](templates/).
6. Independently verify claims, calculations, source versions and approval records; return necessary corrections to the originating specialist. Use check-result on the final task/result pair.
7. Require the investigator's own documented understanding of important methods, assumptions, results and limits. Archive accepted work only after all applicable gates are genuinely met.

If objective records are unavailable, use the source-reconciliation bootstrap, without making scientific claims or decisions.

## Acceptance gates

| Gate | Requirement |
|---|---|
| G0 | Verified scope lock, question and version |
| G1 | Evidence-backed decision rationale |
| G2 | Applicable human/institutional approval and investigator teach-back |
| G3 | Bounded execution and reproducible records |
| G4 | Independent evidence review and correction |
| G5 | Applicable investigator acceptance and archival |

A result does not become scientifically credible merely because the required fields are populated. The validator checks structure, identity claims and task fingerprints; it cannot authenticate identities, permissions or source provenance, evaluate semantic drift, certify analysis validity, or detect fabricated evidence. Treat it as a preflight and handoff checklist, not a security boundary.

## Repository layout

- agents/: nine model-agnostic specialist profiles
- AGENTS.md: research constitution
- PROJECT_BASELINE.md: blank public project context template
- governance.py: command-line task/result checks and prompt assembly
- registry.json: stable role identifiers
- templates/: decision, evidence, notation, issue, review, limitations and work registers
- examples/: bootstrap and runnable synthetic demo
- docs/: privacy and operational usage guidance
- tests/: structural regression tests

## Responsible use and contributions

Read [docs/RESPONSIBLE_USE.md](docs/RESPONSIBLE_USE.md), [CONTRIBUTING.md](CONTRIBUTING.md), and [SECURITY.md](SECURITY.md). Follow your institution's actual policies, journal and funder requirements, consent agreements, and applicable safety and ethics requirements; this framework does not replace them.

Contributions are welcome: improvements to agent prompts, cross-disciplinary profiles, validation tests, documentation and example workflows. Do not submit real participant data, unpublished studies or restricted materials.

License: MIT (see [LICENSE](LICENSE)). Cite the version you use with [CITATION.cff](CITATION.cff). See [MAINTAINERS.md](MAINTAINERS.md) and the [public release checklist](docs/RELEASE_CHECKLIST.md).
