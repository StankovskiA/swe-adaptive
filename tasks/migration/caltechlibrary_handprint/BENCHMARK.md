# caltechlibrary_handprint

**Task:** migration
**Repository:** https://github.com/caltechlibrary/handprint
**Commit:** `1b84db7eeb40dfaa5e4ced9b2cfdb021c1a1ba68`
**Licence:** BSD-3-Clause
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ModuleNotFoundError: No module named 'pkg_resources'

## Baseline

12 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
