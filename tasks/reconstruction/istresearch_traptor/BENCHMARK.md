# istresearch_traptor

**Task:** reconstruction
**Repository:** https://github.com/istresearch/traptor.git
**Commit:** `1dbc9faa7b98bc3ef3cd5a21acb7d8ab7b75652e`
**Licence:** MIT
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

86 passed**, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
