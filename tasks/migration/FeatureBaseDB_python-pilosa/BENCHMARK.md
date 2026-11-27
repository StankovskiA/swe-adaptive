# FeatureBaseDB_python-pilosa

**Task:** migration
**Repository:** https://github.com/FeatureBaseDB/python-pilosa
**Commit:** `ce8945174dd96ad9427d6bf6db9d8b8b3750007c`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ModuleNotFoundError: No module named 'pkg_resources'

## Baseline

113 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
