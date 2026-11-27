# aesara-devs_aemcmc

**Task:** reconstruction
**Repository:** https://github.com/aesara-devs/aemcmc.git
**Commit:** `549406fa090d3e5613e6ed615c7f3902fd444e4e`
**Licence:** MIT
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

42 passed**, 1 deselected, 5 xfailed, 2 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
