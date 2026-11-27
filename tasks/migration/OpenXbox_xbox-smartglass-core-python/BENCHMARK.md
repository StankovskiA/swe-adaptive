# OpenXbox_xbox-smartglass-core-python

**Task:** migration
**Repository:** https://github.com/OpenXbox/xbox-smartglass-core-python
**Commit:** `96e1e0a45db347f66101c3df5eec3f7cb92d1236`
**Licence:** MIT
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ModuleNotFoundError: No module named 'imp'

## Baseline

122 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
