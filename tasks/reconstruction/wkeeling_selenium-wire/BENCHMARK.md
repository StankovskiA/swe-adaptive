# wkeeling_selenium-wire

**Task:** reconstruction
**Repository:** https://github.com/wkeeling/selenium-wire.git
**Commit:** `da1b675fe2cc6dae2e3bb959c1ce95eb1c41830b`
**Licence:** MIT
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

264 passed**, 0 failed, 3 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
