# snok_drf-openapi-tester

**Task:** migration
**Repository:** https://github.com/snok/drf-openapi-tester
**Commit:** `8cc933c54620142ef3fadae003d7adba5645fc1e`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ModuleNotFoundError: No module named 'cgi'

## Baseline

baseline builds and the suite passes (verified at 3.15 migration check)

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
