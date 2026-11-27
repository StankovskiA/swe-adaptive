# subdownloader_subdownloader

**Task:** migration
**Repository:** https://github.com/subdownloader/subdownloader
**Commit:** `a1b5f7827ebbcad8581377a1f0c263966ec859f3`
**Licence:** GPL-3.0
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

error: subprocess-exited-with-error

## Baseline

27 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
