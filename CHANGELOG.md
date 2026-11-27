# Changelog

## v2.0.0 — 2026-11-27

**Status:** benchmark artifact complete and verified. The scoring implementation is released
separately; this repository contains tasks, oracles and documentation.

### Added

- 114 tasks targeting **Python 3.15**: 47 migration failure pairs and 67 reconstruction tasks.
- `tasks/index.json` (schema 2.1) with per-task commit, licence, baseline interpreter, tests,
  failure modes and problem text.
- `VERIFICATION.md` and `verification/reproduction_report.json`: 114/114 tasks reproduced on
  2026-11-27 (baseline and target behaviour as declared).
- `USAGE.md`: build, run and evaluation contract.
- `construction/check_reproduction.py`: static and build-mode audit, resumable and parallel.

### Changed

- Eight instances originally filed as reconstruction had a passing baseline; they are failure pairs
  and moved to `tasks/migration/`.
- Reconstruction tasks now state the starting failure explicitly; `Dockerfile.baseline` is the
  starting environment, not a passing baseline.

### Removed

- `eval/` (v1 harness) and `instances/` (v1, Python 3.13 layout) from the working tree. Both remain in
  git history.
- `microsoft_mysqltoolsservice`, `markhoerth_dremio_client`, `datafold_sqeleton`: repositories no
  longer publicly available.
- Eight instances that already pass at Python 3.15.

### Known gaps

- Reconstruction solvability is demonstrated for the ten recipes used in the study (R1/R2/R3), not
  for all 67.
- Base images use mutable tags; verification is a point-in-time record.
- DOI pending (Zenodo deposit).

## v1.0.0 — Python 3.13

Archived. The v1 layout targeted Python 3.13 and is retained only in git history.
