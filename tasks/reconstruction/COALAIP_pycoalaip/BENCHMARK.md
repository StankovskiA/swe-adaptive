# COALAIP_pycoalaip

**Task:** reconstruction
**Repository:** https://github.com/COALAIP/pycoalaip.git
**Commit:** `cecc8f6ff4733f0525fafcee63647753e832f0be`
**Licence:** Apache-2.0
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

E   TypeError: object of type 'MarkDecorator' has no len()

## Baseline

152 passed**, 224 failed, 52 skipped, 1 error

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
