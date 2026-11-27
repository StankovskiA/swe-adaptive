# nums-project_nums

**Task:** reconstruction
**Repository:** https://github.com/nums-project/nums.git
**Commit:** `f22b157c98c90e2794b7ff53917668d6db4dd448`
**Licence:** Apache-2.0
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

E   ModuleNotFoundError: No module named 'dask'

## Baseline

158 passed**, 15 failed, 11 skipped, 9 errors

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
