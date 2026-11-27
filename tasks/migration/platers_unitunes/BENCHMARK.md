# platers_unitunes

**Task:** migration
**Repository:** https://github.com/platers/unitunes
**Commit:** `c51139a96f1b7836c6bbcab5a4190b3b342da38c`
**Licence:** GPL-3.0
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ERROR: No matching distribution found for dearpygui<2.0.0,>=1.6.2

## Baseline

11 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
