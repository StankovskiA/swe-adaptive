# FederalLab_OpenFed

**Task:** reconstruction
**Repository:** https://github.com/FederalLab/OpenFed.git
**Commit:** `d8ae0799da9fdb3449fe1fcd7ed22d88bebe0e5e`
**Licence:** MIT
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_paillier_crypto.py'.

## Baseline

20 passed**, 1 warning

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
