# achimoraites_Python-Image-Converter

**Task:** migration
**Repository:** https://github.com/achimoraites/Python-Image-Converter
**Commit:** `745e51d24abb13adcda9cc5b63d1c50f1c307308`
**Licence:** MIT
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

error: subprocess-exited-with-error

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
