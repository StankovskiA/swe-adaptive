# makew0rld_md2gemini

**Task:** reconstruction
**Repository:** https://github.com/makew0rld/md2gemini.git
**Commit:** `eaa6634d5c0e7c8911e669376eecbadb38124476`
**Licence:** LGPL
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

59 passed**, 1 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
