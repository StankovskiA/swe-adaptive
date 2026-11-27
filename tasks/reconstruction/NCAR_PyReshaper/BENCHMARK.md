# NCAR_PyReshaper

**Task:** reconstruction
**Repository:** https://github.com/NCAR/PyReshaper.git
**Commit:** `913bc93a07420dadd5ce80d345e39cbe288dddf5`
**Licence:** Apache-2.0
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_cli_parallel.py'.

## Baseline

106 passed**, 0 failures

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
