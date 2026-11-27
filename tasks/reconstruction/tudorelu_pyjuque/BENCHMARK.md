# tudorelu_pyjuque

**Task:** reconstruction
**Repository:** https://github.com/tudorelu/pyjuque.git
**Commit:** `100fb4fdbdac7d0e9ce9284de877714595a8b119`
**Licence:** MIT
**Baseline:** Python 3.9
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

10 passed**, 1 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
