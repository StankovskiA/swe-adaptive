# Orange-OpenSource_pyDcop

**Task:** reconstruction
**Repository:** https://github.com/Orange-OpenSource/pyDcop.git
**Commit:** `a51cc3f7d8ef9ee1f863beeca4ad60490862d2ed`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

769 passed**, 20 skipped, 0 failures

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
