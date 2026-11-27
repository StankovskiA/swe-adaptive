# InseeFrLab_torch-fastText

**Task:** reconstruction
**Repository:** https://github.com/InseeFrLab/torch-fastText.git
**Commit:** `7c4c827eaa0aacf2c43c951e5d35a52fd3ed2c0d`
**Licence:** MIT
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ERROR: No matching distribution found for torch

## Baseline

10 passed**, 0 failures

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
