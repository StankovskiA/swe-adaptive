# alan-turing-institute_CROP

**Task:** reconstruction
**Repository:** https://github.com/alan-turing-institute/CROP.git
**Commit:** `649fdc62e61568d1ee7f9b0d931077288993c0ab`
**Licence:** MIT
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ConftestImportFailure: ModuleNotFoundError: No module named 'cropcore' (from /root/code/tests/conftest.py)

## Baseline

31 passed**, 24 skipped, 19 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
