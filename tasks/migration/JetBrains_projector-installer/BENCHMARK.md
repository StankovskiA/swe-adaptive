# JetBrains_projector-installer

**Task:** migration
**Repository:** https://github.com/JetBrains/projector-installer
**Commit:** `9d926fd75c5463585b900fa505f6b8e243331f46`
**Licence:** Apache-2.0
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

error: subprocess-exited-with-error

## Baseline

39 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
