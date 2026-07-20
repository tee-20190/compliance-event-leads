# F1 BackflowLeads experiment

F1 tests whether near-term NYC backflow compliance events can support a narrow, manually delivered
lead product. The founder's manual v3 audit remains the active critical path.

- `preregistered/v2-t14/` is immutable evidence logic. Never run formatting or refactoring there.
- `instrumentation/` contains byte-preserved source copies from the original working directory.
  They are not the active scheduled logger and retain their historical relative-path assumptions.
- `synthetic/` contains fake examples only.
- `manifests/` records public-source query contracts and migration hashes.

The live audit sheet, raw Socrata exports, logger state, and completed evidence outputs belong outside
Git under the local operational-data boundary.
