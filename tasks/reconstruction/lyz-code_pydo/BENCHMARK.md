# lyz-code_pydo

**Task:** reconstruction
**Repository:** https://github.com/lyz-code/pydo.git
**Commit:** `d974eafe8db4adb6dbb1e47d273b7cbbd24dbd7b`
**Licence:** GPL-3.0
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

114 passed**, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
