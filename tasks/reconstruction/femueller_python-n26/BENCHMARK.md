# femueller_python-n26

**Task:** reconstruction
**Repository:** https://github.com/femueller/python-n26.git
**Commit:** `b988aa021f89fa2d37764e3f01bd7e9980d4834d`
**Licence:** MIT
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

See NOTES.md

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
