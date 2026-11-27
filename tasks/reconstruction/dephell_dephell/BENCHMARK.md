# dephell_dephell

**Task:** reconstruction
**Repository:** https://github.com/dephell/dephell
**Commit:** `de96f01fcfd8dd620b049369a8ec30dde566c5de`
**Licence:** MIT
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while loading conftest '/root/code/tests/conftest.py'.

## Baseline

277 passed, 2 deselected, 2 xfailed, 4 xpassed, 47 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
