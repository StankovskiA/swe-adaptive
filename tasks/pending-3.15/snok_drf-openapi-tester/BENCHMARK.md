# snok_drf-openapi-tester

**Task:** migration-or-reconstruction
**Repository:** https://github.com/snok/drf-openapi-tester
**Commit:** `8cc933c54620142ef3fadae003d7adba5645fc1e`
**Licence:** 
**Baseline:** Python 3.10
**Target:** Python 3.15 (pending rebuild; current artefacts target 3.13)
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
