# python-acoustics_python-acoustics

**Task:** migration-or-reconstruction
**Repository:** https://github.com/python-acoustics/python-acoustics
**Commit:** `99d79206159b822ea2f4e9d27c8b2fbfeb704d38`
**Licence:** 
**Baseline:** Python 3.8
**Target:** Python 3.13
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

E   ImportError: cannot import name 'sph_harm' from 'scipy.special'

## Baseline

381 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
