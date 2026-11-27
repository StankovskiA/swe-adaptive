# zmievsa_autograder

**Task:** reconstruction
**Repository:** https://github.com/zmievsa/autograder.git
**Commit:** `5936028ec5012f6c760eb45d3da2e46d695c5179`
**Licence:** GPL-3.0
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ERROR: Package 'autograder' requires a different Python: 3.15.0 not in '<3.12,>=3.8'

## Baseline

13 passed**, 2 failed, 1 deselected

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
