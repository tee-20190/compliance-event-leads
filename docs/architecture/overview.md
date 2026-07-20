# Architecture overview

The repository is one installable Python modular monolith. It is optimized for solo operation,
agent comprehension, reproducible evidence, and stage-gated expansion.

Dependency direction is:

```text
CLI / future operator interface
              |
              v
      application services
              |
              v
            domain

external APIs -> adapters -> application ports
local files   -> adapters -> application ports
SQLite        -> adapters -> application ports
```

The domain remains pure. Application services coordinate named domain rules through structural
ports. Adapters translate source-specific fields and transports at the boundary. Experiment scripts
do not become a second application package, and frozen preregistered logic never imports mutable
production code.

The present foundation deliberately has no operator workflow or persistence implementation. Those
are introduced only by issues authorized by the stage gates in `PROJECT_STATE.md`.
