# gmr_tredis

**Task:** reconstruction
**Repository:** https://github.com/gmr/tredis
**Commit:** `2e91c6a58a35460be0525c51ac6a98fde3b506ad`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

192 passed, 5 deselected

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
