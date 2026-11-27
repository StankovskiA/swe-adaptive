# comtravo_ctparse

**Task:** migration
**Repository:** https://github.com/comtravo/ctparse
**Commit:** `6e7817565829a2875f839f7392f1b896376c2e24`
**Licence:** MIT
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ModuleNotFoundError: No module named 'imp'

## Baseline

479 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
