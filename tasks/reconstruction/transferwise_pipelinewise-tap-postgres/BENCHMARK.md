# transferwise_pipelinewise-tap-postgres

**Task:** reconstruction
**Repository:** https://github.com/transferwise/pipelinewise-tap-postgres
**Commit:** `fa3b75bfb1add98f7c7905e6bcff9ac0b4f779a1`
**Licence:** GPL-3.0
**Baseline:** Python 3.9
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ERROR: Package 'pipelinewise-tap-postgres' requires a different Python: 3.15.0 not in '<3.10,>=3.7'

## Baseline

112 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
