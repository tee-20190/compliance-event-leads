# Public-source schema drift

The scheduled live-contract workflow performs small read-only probes. It never becomes the
production logger.

When a contract fails:

1. Confirm the public source is available and the failure is not transient.
2. Capture only field names, response status, and a minimal redacted example outside private logs.
3. Open a `type:source-drift` issue with the affected dataset and first observed time.
4. Compare the source manifest and boundary adapter; do not patch domain policy with source-native
   field names.
5. Update or version the adapter and contract fixture with regression coverage.
6. Never alter frozen preregistered code to accommodate drift.

If a required field disappeared, pause dependent validation or fulfillment rather than silently
guessing or dropping records.
