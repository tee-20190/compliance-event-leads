# Privacy boundaries

The repository boundary is stricter than the public/private origin of individual fields. Bulk public
source snapshots can still reveal the commercial selection strategy and create unnecessary data
retention, so they remain local.

Tracked content contains code, contracts, schemas, hashes, redacted aggregates, and synthetic or
minimal public fixtures. The ignored `var/` tree contains raw pulls, databases, contacts, audits,
buyers, payments, logs, exports, reports, and backups.

Logs must use stable internal identifiers and aggregate counts. They must not print phone numbers,
emails, credentials, buyer identities, payment details, or private audit notes. Delivery history,
when authorized, is append-only; correction is represented by a replacement record, not deletion.
