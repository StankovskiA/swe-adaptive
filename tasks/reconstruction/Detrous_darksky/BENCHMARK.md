# Detrous_darksky

**Task:** reconstruction
**Repository:** https://github.com/Detrous/darksky
**Commit:** `70c918e45e559aaed3ba1132c873825bed27a792`
**Licence:** MIT
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_forecast.py'.

## Baseline

20 passed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
