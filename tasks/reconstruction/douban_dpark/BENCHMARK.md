# douban_dpark

**Task:** reconstruction
**Repository:** https://github.com/douban/dpark
**Commit:** `02343b8a4f957711f6deda8ce80642878e28f1e3`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_serialize.py'.

## Baseline

146 passed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
