# cloudant_python-cloudant

**Task:** reconstruction
**Repository:** https://github.com/cloudant/python-cloudant.git
**Commit:** `1fb0bb577e8fba6dbf95919d1e5f6326057e0b01`
**Licence:** Apache-2.0
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/integration/changes_test.py'.

## Baseline

174 passed**, 488 failed, 25 skipped, 26 errors

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
