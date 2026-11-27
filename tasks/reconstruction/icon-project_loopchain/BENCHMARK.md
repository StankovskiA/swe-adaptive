# icon-project_loopchain

**Task:** reconstruction
**Repository:** https://github.com/icon-project/loopchain.git
**Commit:** `41b940e762f8abbffcfdea0da3317c64e6b78ced`
**Licence:** Apache-2.0
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

E   ModuleNotFoundError: No module named 'iconsdk'

## Baseline

230 passed**, 24 skipped, 3 xfailed, 14 xpassed, 63 errors, 6 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
