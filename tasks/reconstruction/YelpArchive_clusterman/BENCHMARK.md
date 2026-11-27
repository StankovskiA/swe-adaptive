# YelpArchive_clusterman

**Task:** reconstruction
**Repository:** https://github.com/YelpArchive/clusterman.git
**Commit:** `55d0831d80d809b1b1d1a9120712fa6c076cac50`
**Licence:** Apache-2.0
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

489 passed**, 95 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
