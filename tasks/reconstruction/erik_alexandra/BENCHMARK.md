# erik_alexandra

**Task:** reconstruction
**Repository:** https://github.com/erik/alexandra
**Commit:** `54d5c0b617c4f7dbd26e06128655fa05f850ac1c`
**Licence:** ISC
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

17 passed, 1 skipped, 1 deselected

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
