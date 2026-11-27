# fcakyon_pywhisper

**Task:** reconstruction
**Repository:** https://github.com/fcakyon/pywhisper.git
**Commit:** `eff71e539198f44a36edb309d5b80fae0fe8ebc9`
**Licence:** MIT
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ERROR: No matching distribution found for torch

## Baseline

4 passed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
