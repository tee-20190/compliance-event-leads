# ADR 0003: Use SQLite only when Stage B authorizes storage

## Context

No paid fulfillment operator workflow is authorized during Stage A. When one is justified, a single
operator needs auditable local persistence without a database server.

## Decision

After Stage B, use plain forward-only SQL migrations and a narrow SQLite adapter. Do not add an ORM
or server database initially.

## Alternatives rejected

PostgreSQL, managed databases, and ORM migration stacks impose deployment and abstraction costs
before operational evidence exists.

## Consequences

The future schema must enable foreign keys, WAL, UTC timestamps, deterministic identities, unique
constraints, and append-only observation/delivery history. The present foundation implements none
of it.

## Reversal conditions

Introduce a second storage adapter only when measured concurrency, hosting, or operational
reliability requirements exceed SQLite's role.
