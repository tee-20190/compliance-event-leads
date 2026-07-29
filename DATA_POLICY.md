# Data policy

Git is the code, protocol, and decision record. It is not the operational database.

## Allowed in Git

- Source code, tests, schemas, query definitions, SQL migrations, and documentation.
- Synthetic fixtures and deliberately tiny, redacted public examples.
- Hash manifests and immutable preregistered scripts.
- Redacted aggregate evidence reports that contain no row-level private data.

## Never commit

- Environment files or credentials.
- Raw source dumps, logger state, logs, backups, browser sessions, or databases.
- Completed audit sheets, private audit notes, suppression lists, or delivery ledgers.
- Enriched phone numbers or email addresses.
- Buyer identities, correspondence, payment records, or Stripe secrets.

Operational data belongs below `var/`, grouped into `raw/`, `state/`, `private/`, `logs/`,
`exports/`, `reports/`, and `backups/`. That tree is ignored except for `var/README.md`. Tests use
synthetic or redacted data only and must not log private fields.

Public origin does not make a bulk source snapshot appropriate for Git. Retain only the query
contract, content hash, and a minimal redacted fixture needed to reproduce a test.
