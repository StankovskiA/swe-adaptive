# dstl_YAWNING-TITAN

**Task:** migration-or-reconstruction
**Repository:** https://github.com/dstl/YAWNING-TITAN
**Commit:** `db25f45309dd37f61c157283fa459151a2afa465`
**Licence:** 
**Baseline:** Python 3.10.14
**Target:** Python 3.15 (pending rebuild; current artefacts target 3.13)
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

This benchmark assesses an agent's ability to update a Python project's dependencies and source code to support a newer Python version.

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
