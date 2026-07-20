# ADR 0003: Defer SQLite until Stage B

## Context

Stage A is a manual evidence-gathering workflow. No paid fulfillment operator workflow or durable
application storage is authorized yet.

## Decision

Do not create a schema, migration file, migration runner, SQLite adapter, or `migrations/` directory
before Stage B. If Stage B passes, prefer plain forward-only SQL and a narrow SQLite adapter before
considering an ORM or database server.

## Alternatives rejected

A no-op initial migration still creates a premature structural promise. PostgreSQL, managed
databases, and ORM stacks add operational and abstraction costs before evidence requires them.

## Consequences

The repository foundation stores no operational records. Stage B design work must specify foreign
keys, WAL, UTC timestamps, deterministic identities, unique constraints, append-only observations,
and backup/recovery before persistence is implemented.

## Reversal conditions

Stage B payment evidence plus an approved implementation issue may authorize the first SQLite
schema. A server database requires measured hosting, concurrency, or reliability needs and a new
ADR.
