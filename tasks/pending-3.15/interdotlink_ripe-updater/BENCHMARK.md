# interdotlink_ripe-updater

**Task:** migration-or-reconstruction
**Repository:** interdotlink/ripe-updater
**Commit:** `dc08fddac3a619181cd663d944c19a645b1356ed`
**Licence:** 
**Baseline:** Python 3.10.20
**Target:** Python 3.13
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ModuleNotFoundError: No module named 'pkg_resources'

## Baseline

not recorded

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
