# datarobot_batch-scoring

**Task:** reconstruction
**Repository:** https://github.com/datarobot/batch-scoring
**Commit:** `37cc850036223adfd120b01c153b049bcbb2171c`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

188 passed, 2 deselected, 1 xfailed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
