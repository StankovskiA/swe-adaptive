# blue-oil_blueoil

**Task:** migration
**Repository:** https://github.com/blue-oil/blueoil
**Commit:** `0c9160b524b17482d59ae48a0c11384f1d26dccc`
**Licence:** Apache-2.0
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

Expected: AttributeError: module 'configparser' has no attribute 'SafeConfigParser'

## Baseline

baseline builds and the suite passes (verified at 3.15 migration check)

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
