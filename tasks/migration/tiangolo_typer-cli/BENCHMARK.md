# tiangolo_typer-cli

**Task:** migration
**Repository:** https://github.com/tiangolo/typer-cli
**Commit:** `36a49a4ec532bc3d6ad138aa46d7e6ac8c092940`
**Licence:** MIT
**Baseline:** Python 3.9
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

error: subprocess-exited-with-error

## Baseline

41 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
