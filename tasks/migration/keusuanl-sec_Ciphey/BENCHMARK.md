# keusuanl-sec_Ciphey

**Task:** migration
**Repository:** https://github.com/keusuanl-sec/Ciphey.git
**Commit:** `a131f6ea97e9f2618e55593c009d9bc01c1e3bd8`
**Licence:** MIT
**Baseline:** Python 3.9
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ERROR: No matching distribution found for cipheycore<0.4.0,>=0.3.2

## Baseline

61 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
