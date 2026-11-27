# datafold_sqeleton

**Task:** reconstruction
**Repository:** datafold/sqeleton
**Commit:** `4fc9d366a7b8399ba50d55e419a203f5cc5f27ef`
**Licence:** MIT
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_database.py'.

## Baseline

28 passed**, 17 failed, 1 skipped, 2 errors

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
