# uvacw_osd2f

**Task:** migration
**Repository:** https://github.com/uvacw/osd2f
**Commit:** `90fc2882bb386a9d00fd4dfc802aeaabb6371148`
**Licence:** GPL-3.0
**Baseline:** Python 3.9
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

error: subprocess-exited-with-error

## Baseline

55 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
