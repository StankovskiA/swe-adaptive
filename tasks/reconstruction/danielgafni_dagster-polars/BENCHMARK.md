# danielgafni_dagster-polars

**Task:** reconstruction
**Repository:** https://github.com/danielgafni/dagster-polars.git
**Commit:** `535596e85038db9138a621c54ce2147189c49072`
**Licence:** Apache-2.0
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while loading conftest '/root/code/tests/conftest.py'.

## Baseline

22 passed**, 53 failed, 5 rerun

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
