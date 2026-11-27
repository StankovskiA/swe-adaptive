# encode_databases

**Task:** reconstruction
**Repository:** https://github.com/encode/databases.git
**Commit:** `ae3fb16f40201d9ed0ed31bea31a289127169568`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

E   AssertionError: TEST_DATABASE_URLS is not set.

## Baseline

11 passed**, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
