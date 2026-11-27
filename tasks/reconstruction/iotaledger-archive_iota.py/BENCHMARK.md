# iotaledger-archive_iota.py

**Task:** reconstruction
**Repository:** https://github.com/iotaledger-archive/iota.py.git
**Commit:** `f596c1ac0d9bcbceda1cf6109cd921943a6599b3`
**Licence:** MIT
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

826 passed**, 4 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
