# ADR 0004: Gate implementation by commercial evidence

## Context

Fast implementation can create speculative product surface that distracts from the manual audit and
paid validation path.

## Decision

Before each substantive build, require a scoped issue with its authorizing stage gate, business
rules, allowed files, privacy impact, executable acceptance tests, rollback, and explicit non-goals.

## Alternatives rejected

Roadmap-driven platform construction and opportunistic feature accumulation would spend effort
before demand and delivery quality are proven.

## Consequences

Stage A permits repository and experiment infrastructure. Stage B permits the smallest internal
operator tool. Stage C permits carefully measured expansion. Buyer-facing product work waits until
the repeat-purchase evidence specified for Stage D.

## Reversal conditions

Only explicit evidence and a written decision may change a gate. Ease or speed of implementation is
not itself evidence.
