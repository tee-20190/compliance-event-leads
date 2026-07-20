# ADR 0001: Use one Python modular monolith

## Context

One founder and collaborating agents must be able to understand and verify the whole validation
system. There is one package, one dependency lifecycle, and no authorized hosted product.

## Decision

Use one private repository and one `src/`-layout Python package with explicit domain, application,
and adapter boundaries.

## Alternatives rejected

Microservices, frontend/backend repositories, and a multi-package `uv` workspace add coordination
and deployment ceremony without a present isolation benefit.

## Consequences

There is one lockfile, issue history, test suite, and architectural source of truth. Internal
boundaries must be enforced in code review and tests.

## Reversal conditions

Reconsider a workspace only when distinct deployables or packages have genuinely independent
dependency or release lifecycles, as described in the root project contract.
