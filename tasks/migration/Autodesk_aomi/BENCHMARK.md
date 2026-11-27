# Autodesk_aomi

**Task:** migration
**Repository:** https://github.com/Autodesk/aomi
**Commit:** `84da2dfb0424837adf9c4ddc1aa352e942bb7a4a`
**Licence:** MIT
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ModuleNotFoundError: No module named 'pkg_resources'

## Baseline

46 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
