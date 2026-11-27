# tox-dev_tox-travis

**Task:** reconstruction
**Repository:** https://github.com/tox-dev/tox-travis.git
**Commit:** `fd98366ef28b44e2001f4b491573290f1908be91`
**Licence:** MIT
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

55 passed**, 0 failed, 1 xfailed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
