# aesara-devs_aeppl

**Task:** reconstruction
**Repository:** https://github.com/aesara-devs/aeppl.git
**Commit:** `e50360c4501b5757e46f60ecc6620806b11b4f9c`
**Licence:** MIT
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

373 passed**, 11 xfailed, 0 failures

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
