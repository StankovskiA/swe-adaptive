# python-consul_python-consul

**Task:** migration-or-reconstruction
**Repository:** https://github.com/python-consul/python-consul
**Commit:** `a91daae20c72625e764c10b5a98010df6b442238`
**Licence:** 
**Baseline:** Python 3.10
**Target:** Python 3.15 (pending rebuild; current artefacts target 3.13)
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

AttributeError: module 'pkgutil' has no attribute 'ImpImporter'

## Baseline

not recorded

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
