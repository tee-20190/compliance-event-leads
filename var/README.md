# Local operational data

Everything below `var/` is local and ignored by Git. Create directories only when an authorized
workflow needs them:

```text
var/
├── raw/
│   ├── oath/
│   ├── hpd/
│   └── dohmh/
├── state/
├── private/
│   ├── audit/
│   ├── contacts/
│   ├── buyers/
│   └── payments/
├── logs/
├── exports/
├── reports/
└── backups/
```

Do not force-add these files. They require a backup and recovery process separate from Git. The
foundation build intentionally did not copy the live audit, source dumps, state CSVs, logs, buyer or
payment data, or backups from the original working directory.
