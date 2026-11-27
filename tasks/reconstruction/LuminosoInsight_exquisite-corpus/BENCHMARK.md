# LuminosoInsight_exquisite-corpus

**Task:** reconstruction
**Repository:** https://github.com/LuminosoInsight/exquisite-corpus.git
**Commit:** `3a6201583f40e4f29edb1d913eeb35f164511d78`
**Licence:** MIT
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

46 passed**, 6 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
