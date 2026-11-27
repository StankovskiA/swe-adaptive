# SebRut_pygrocy

**Task:** migration-or-reconstruction
**Repository:** https://github.com/SebRut/pygrocy
**Commit:** `9db6f6186f6484f989f0533e01f474976953232e`
**Licence:** 
**Baseline:** Python 3.10
**Target:** Python 3.13
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

pygrocy/grocy_api_client.py:795: in get_generic_objects_for_type

## Baseline

125 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
