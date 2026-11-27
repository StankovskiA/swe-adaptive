# iterative_mlem

**Task:** migration-or-reconstruction
**Repository:** https://github.com/iterative/mlem
**Commit:** `9aa89423f6f0f38dba50c3dc04fc7674738f1260`
**Licence:** 
**Baseline:** Python 3.8
**Target:** Python 3.15 (pending rebuild; current artefacts target 3.13)
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ModuleNotFoundError: No module named 'isort.deprecated'

## Baseline

not recorded

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
