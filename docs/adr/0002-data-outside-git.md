# ADR 0002: Keep operational data outside Git

## Context

Validation uses raw public-source extracts, logger state, audit rows, contacts, and potentially buyer
and payment information. Git history is durable and replicated.

## Decision

Keep operational data beneath the ignored `var/` root. Track only code, schemas, query contracts,
hashes, synthetic or tiny redacted fixtures, and redacted aggregate evidence.

## Alternatives rejected

Tracking raw dumps or completed audits for convenience creates privacy, repository-size, and history
remediation risks. Extension-wide CSV/JSON ignores would also block safe fixtures.

## Consequences

Local backup and recovery require a separate runbook. Repository hygiene runs in every authoritative
verification pass.

## Reversal conditions

None for private operational data. A specific sanitized public artifact may be admitted only through
review that demonstrates minimality and documents provenance.
