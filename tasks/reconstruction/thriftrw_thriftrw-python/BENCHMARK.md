# thriftrw_thriftrw-python

**Task:** reconstruction
**Repository:** https://github.com/thriftrw/thriftrw-python.git
**Commit:** `7afc446a3f474912e79bd1679b6440640c8d4dcf`
**Licence:** MIT
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

313 passed**, 8 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
