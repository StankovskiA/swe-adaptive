# openwisp_django-ipam

**Task:** reconstruction
**Repository:** https://github.com/openwisp/django-ipam
**Commit:** `4c739f16b52f7ff282201fa1585e7e42284f08e5`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

69 passed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
