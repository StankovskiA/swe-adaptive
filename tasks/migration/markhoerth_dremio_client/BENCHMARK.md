# markhoerth_dremio_client

**Task:** migration
**Repository:** https://github.com/markhoerth/dremio_client
**Commit:** `10e9b22f2cade17d25671b615a04b1c13752593f`
**Licence:** Apache-2.0
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

| ? | Unknown error — see raw output above | Investigate manually |

## Baseline

12 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
