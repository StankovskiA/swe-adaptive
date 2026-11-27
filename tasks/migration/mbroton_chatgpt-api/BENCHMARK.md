# mbroton_chatgpt-api

**Task:** migration
**Repository:** https://github.com/mbroton/chatgpt-api
**Commit:** `4f241e82d567b0d0b973e085d8ce2799e9a681f8`
**Licence:** MIT
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ERROR: No matching distribution found for pytest_httpx==0.21.2

## Baseline

22 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
