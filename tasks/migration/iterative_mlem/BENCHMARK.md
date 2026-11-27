# iterative_mlem

**Task:** migration
**Repository:** https://github.com/iterative/mlem
**Commit:** `9aa89423f6f0f38dba50c3dc04fc7674738f1260`
**Licence:** Apache-2.0
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ModuleNotFoundError: No module named 'isort.deprecated'

## Baseline

The baseline builds and its suite passes.

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
