# diogobaeder_pycket

**Task:** reconstruction
**Repository:** https://github.com/diogobaeder/pycket
**Commit:** `7c8ff4f8b788f4c51ca7a462f7fb41fe1845b080`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

38 passed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
