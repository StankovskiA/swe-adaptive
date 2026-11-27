# microsoft_AdaMix

**Task:** reconstruction
**Repository:** https://github.com/microsoft/AdaMix.git
**Commit:** `d361e9d6a24cb44d6d6169337128a0cf6feb6e1d`
**Licence:** Apache-2.0
**Baseline:** Python 3.9
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

1542 passed**, 224 failed, 4564 skipped, 39 collection errors

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
