# Database migrations

Migrations are numbered, forward-only, and applied in filename order. Never edit an applied
migration; add the next number. SQLite-backed operator storage is not authorized until Stage B.

`0001_initial.sql` is an intentionally non-executable foundation marker. It documents the gate and
must not be treated as an applied migration. The first operational schema must be proposed through
a Stage B implementation issue and a new ADR before any migration runner exists.
