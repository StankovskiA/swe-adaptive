# facebookresearch_mega

**Task:** reconstruction
**Repository:** https://github.com/facebookresearch/mega.git
**Commit:** `aeaa4b44592cd1d60a9a34554e359eda2a62b03b`
**Licence:** MIT
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_average_checkpoints.py'.

## Baseline

79 passed**, 11 skipped, 6 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
