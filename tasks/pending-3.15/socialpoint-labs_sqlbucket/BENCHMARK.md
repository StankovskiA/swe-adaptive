# socialpoint-labs_sqlbucket

**Task:** migration-or-reconstruction
**Repository:** https://github.com/socialpoint-labs/sqlbucket
**Commit:** `72aa1d8eb627d8822e629aeed531367b5ae41ca0`
**Licence:** 
**Baseline:** Python 3.10
**Target:** Python 3.15 (pending rebuild; current artefacts target 3.13)
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

AttributeError: 'build_ext' object has no attribute 'cython_sources'

## Baseline

57 passed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
