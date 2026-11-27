# staticdev_irpf-cei

**Task:** migration
**Repository:** https://github.com/staticdev/irpf-cei
**Commit:** `e2f3f793b2866f743207321eb73cc6f3a0a652a0`
**Licence:** MIT
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ModuleNotFoundError: No module named 'pkg_resources'

## Baseline

47 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
