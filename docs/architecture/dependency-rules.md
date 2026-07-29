# Dependency rules

- `domain` may use the Python standard library but not adapters, HTTP, SQLite, environment
  variables, CLI/UI frameworks, email, or payment providers.
- `application` may depend on domain types and its own protocols. It must not instantiate source or
  storage adapters directly.
- `adapters` may depend inward on application ports and domain types. Source-native field names are
  translated here.
- `cli` may compose authorized application services. It must not contain hidden business policy.
- `experiments` may wrap validation work but are not reusable application modules.
- Frozen preregistration directories are self-contained and excluded from formatting and type
  checking.

Avoid catch-all modules such as `utils.py`, `helpers.py`, `common.py`, and `misc.py` under the
maintained package. Add a module only when it has one durable responsibility.
