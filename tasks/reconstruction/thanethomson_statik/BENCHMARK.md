# thanethomson_statik

**Task:** reconstruction
**Repository:** https://github.com/thanethomson/statik.git
**Commit:** `5d30c646b0190fa6ce13c739739a3c2b94e85775`
**Licence:** MIT
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

48 passed**, 0 failed, 4 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
