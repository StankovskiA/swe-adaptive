# gak_pycallgraph

**Task:** reconstruction
**Repository:** https://github.com/gak/pycallgraph.git
**Commit:** `0fc5e7aef839d92d525e481e547402dcc0b296d5`
**Licence:** GPL-2.0
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

E   AttributeError: 'dict' object has no attribute 'iteritems'

## Baseline

17 passed**, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
