# jordaneremieff_djantic

**Task:** migration-or-reconstruction
**Repository:** jordaneremieff/djantic
**Commit:** `2b78e44fed8876967ffbabf866473b846bc77368`
**Licence:** 
**Baseline:** Python 3.10.20
**Target:** Python 3.13
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ModuleNotFoundError: No module named 'cgi'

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
