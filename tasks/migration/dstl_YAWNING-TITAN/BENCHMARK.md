# dstl_YAWNING-TITAN

**Task:** migration
**Repository:** https://github.com/dstl/YAWNING-TITAN
**Commit:** `db25f45309dd37f61c157283fa459151a2afa465`
**Licence:** MIT
**Baseline:** Python 3.10.14
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

This benchmark assesses an agent's ability to update a Python project's dependencies and source code to support a newer Python version.

## Baseline

The baseline builds and its suite passes.

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
