# python-consul_python-consul

**Task:** migration
**Repository:** https://github.com/python-consul/python-consul
**Commit:** `a91daae20c72625e764c10b5a98010df6b442238`
**Licence:** MIT
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

AttributeError: module 'pkgutil' has no attribute 'ImpImporter'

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
