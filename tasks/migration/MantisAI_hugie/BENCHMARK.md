# MantisAI_hugie

**Task:** migration
**Repository:** https://github.com/MantisAI/hugie
**Commit:** `41d36c93c8b9ea74a1b93883fefd5812e7535bca`
**Licence:** MIT
**Baseline:** Python 3.9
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
