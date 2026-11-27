# rjagerman_shoelace

**Task:** reconstruction
**Repository:** https://github.com/rjagerman/shoelace
**Commit:** `96480ab16a7bd396b77dac8a323865ac0a192637`
**Licence:** MIT
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/test/test_dataset.py'.

## Baseline

33 passed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
