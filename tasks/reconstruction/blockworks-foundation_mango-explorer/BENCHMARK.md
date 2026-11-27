# blockworks-foundation_mango-explorer

**Task:** reconstruction
**Repository:** https://github.com/blockworks-foundation/mango-explorer.git
**Commit:** `38deab45e2ae96dc68926973957cb0fb6ea643e5`
**Licence:** MIT
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ERROR: Package 'mango-explorer' requires a different Python: 3.15.0 not in '<3.11,>=3.9'

## Baseline

306 passed**, 1 deselected

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
