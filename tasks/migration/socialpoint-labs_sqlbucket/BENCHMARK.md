# socialpoint-labs_sqlbucket

**Task:** migration
**Repository:** https://github.com/socialpoint-labs/sqlbucket
**Commit:** `72aa1d8eb627d8822e629aeed531367b5ae41ca0`
**Licence:** MIT
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

AttributeError: 'build_ext' object has no attribute 'cython_sources'

## Baseline

baseline builds and the suite passes (verified at 3.15 migration check)

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
