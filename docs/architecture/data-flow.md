# Data flow

## Validation stage

```text
read-only public source
        |
        v
legacy validation instrument ----> ignored local raw/state files
        |                                      |
        v                                      v
query + hash manifests in Git       founder's private manual audit
        |                                      |
        +----------------------+---------------+
                               v
                  frozen preregistered analyzer
                               |
                               v
                redacted aggregate evidence pack
```

Raw source payloads, audit rows, enriched contacts, logger state, and reports containing private
fields never enter Git. Live contract CI fetches only the smallest read-only response needed to
verify field availability and does not persist it.

After Stage B, a separately approved design may route adapter-shaped source records through
application services into local SQLite. That flow does not exist in the foundation build.
