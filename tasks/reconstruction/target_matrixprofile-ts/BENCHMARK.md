# target_matrixprofile-ts

**Task:** reconstruction
**Repository:** https://github.com/target/matrixprofile-ts.git
**Commit:** `6a6f62b72d351f958118a127e81b20469f13b0e7`
**Licence:** Apache-2.0
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

96 passed**, 0 failed, 2 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
