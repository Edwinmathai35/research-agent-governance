# Public release checklist

Before publishing the repository:

- [ ] Maintainer confirms the repository name, copyright attribution, contributor attribution and proposed MIT license.
- [ ] Citation metadata reflects the intended public authors or project entity, version and actual repository URL.
- [ ] Verify ownership or permission for every contributed artifact. Confirm that documentation and example data are suitable for open distribution.
- [ ] Review all files and the staged Git diff for private project details, data, secrets, approvals, restricted research records and accidental generated prompts. Review Git history separately if importing an existing history; do not publish private history.
- [ ] Run the local regression suite plus the synthetic demonstration, and confirm no private context is committed.
- [ ] Verify the example output is unmistakably synthetic and no unperformed review or scientific validation is represented as real.
- [ ] Create a clean Git repository, configure the intended visibility, verify the correct account/organization, publish the clean files, and check the remote contents.
- [ ] Verify automated CI on the remote repository. Mark a release only after the intended review and test checks.
- [ ] Configure maintainers, reporting channels and contribution instructions. Correct attribution and contact details before announcing the project.

Do not copy the private research repository into a public one. A clean, allowlisted export is safer than trying to redact a private Git history.
