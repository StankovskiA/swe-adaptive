# openedx-unsupported_xblock-utils

**Task:** reconstruction
**Repository:** https://github.com/openedx-unsupported/xblock-utils.git
**Commit:** `7a88cb9b5cc56ff6b23f6ffcb320667b1ea27e92`
**Licence:** GPL-3.0
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

62 passed**, 24 failed, 30 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
