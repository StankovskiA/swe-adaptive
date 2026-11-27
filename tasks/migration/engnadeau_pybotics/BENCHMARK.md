# engnadeau_pybotics

**Task:** migration
**Repository:** https://github.com/engnadeau/pybotics
**Commit:** `ab8e188a387447f9ce47aedcfacad487f4d0135a`
**Licence:** MIT
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ERROR: Package 'pybotics' requires a different Python: 3.15.0 not in '<3.13,>=3.9'

## Baseline

36 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
