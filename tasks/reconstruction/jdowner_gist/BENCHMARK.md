# jdowner_gist

**Task:** reconstruction
**Repository:** https://github.com/jdowner/gist.git
**Commit:** `b967010044f89b366cc7f2ebe981d81d6a3a0c1a`
**Licence:** MIT
**Baseline:** Python 3.9
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

Python 3.15 installation fails; the baseline suite also fails at the recorded interpreter. See NOTES.md for the captured output.

## Baseline

64 passed**, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
