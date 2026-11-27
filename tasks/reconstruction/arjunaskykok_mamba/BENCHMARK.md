# arjunaskykok_mamba

**Task:** reconstruction
**Repository:** https://github.com/arjunaskykok/mamba
**Commit:** `830bc3784d47d01d04be77d68ec594fec9aa4aa6`
**Licence:** LGPL
**Baseline:** Python 3.9
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ERROR: No matching distribution found for blake2b-py<0.2,>=0.1.4

## Baseline

16 passed, 8 deselected

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
