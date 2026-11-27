# seandstewart_typical

**Task:** migration
**Repository:** https://github.com/seandstewart/typical
**Commit:** `25873c57a2ae05c825b57fface21d05305480d85`
**Licence:** MIT
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ERROR: No matching distribution found for numpy==1.21.4

## Baseline

841 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
