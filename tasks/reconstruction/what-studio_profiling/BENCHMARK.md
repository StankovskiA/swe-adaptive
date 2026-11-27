# what-studio_profiling

**Task:** reconstruction
**Repository:** https://github.com/what-studio/profiling.git
**Commit:** `824ae554b35909ecbb8aead8853429573e70aeee`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

30 passed**, 5 failed, 4 skipped, 4 errors, 5 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
