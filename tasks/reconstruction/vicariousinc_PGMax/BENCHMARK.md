# vicariousinc_PGMax

**Task:** reconstruction
**Repository:** https://github.com/vicariousinc/PGMax.git
**Commit:** `78a498f619e6294859f765a2b5d79a67ab86e74a`
**Licence:** MIT
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ValueError, match=re.escape("Expected num_states shape (3,). Got (4,).")

## Baseline

21 passed**, 1 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
