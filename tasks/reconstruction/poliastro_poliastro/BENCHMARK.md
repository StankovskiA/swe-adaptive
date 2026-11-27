# poliastro_poliastro

**Task:** reconstruction
**Repository:** https://github.com/poliastro/poliastro.git
**Commit:** `21fd7719e89a7d22b4eac63141a60a7f1b01768c`
**Licence:** MIT
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_spheroid_location.py'.

## Baseline

1006 passed**, 14 failed, 13 skipped, 8 xfailed, 1 xpassed, 14 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
