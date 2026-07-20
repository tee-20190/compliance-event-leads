# Security policy

This is a private, validation-stage repository. Report suspected vulnerabilities privately to the
repository owner through GitHub's private vulnerability reporting channel. Do not open a public
issue containing secrets, private operational data, contact details, buyer information, or exploit
instructions.

If a credential may have entered Git history, stop work, revoke and rotate it first, preserve the
relevant audit trail, and then coordinate history remediation. Deleting the working-tree file alone
is not sufficient.

Dependencies are locked, audited weekly, and updated only through reviewed pull requests. GitHub
Actions use read-only token permissions and full commit-SHA pins. See `DATA_POLICY.md` for the data
boundary and `docs/runbooks/private-data-recovery.md` for containment steps.
