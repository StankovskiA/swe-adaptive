# Gsllchb_Handright

**Task:** migration
**Repository:** https://github.com/Gsllchb/Handright
**Commit:** `7a52cb0ee8f3d333ab754dd94c0f2d8c3e364b75`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

error: subprocess-exited-with-error

## Baseline

16 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
