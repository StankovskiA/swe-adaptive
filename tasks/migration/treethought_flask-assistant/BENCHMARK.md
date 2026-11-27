# treethought_flask-assistant

**Task:** migration
**Repository:** https://github.com/treethought/flask-assistant
**Commit:** `0cb4f20ca60f04e57b36d6eb127b10b403772c78`
**Licence:** Apache-2.0
**Baseline:** Python 3.9
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ModuleNotFoundError: No module named 'pkg_resources'

## Baseline

17 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
