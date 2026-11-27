# datamole-ai_edvart

**Task:** reconstruction
**Repository:** https://github.com/datamole-ai/edvart.git
**Commit:** `5733bf36868806cf2c09dd5ae6a98cbd3101b0ff`
**Licence:** MIT
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ERROR: Package 'edvart' requires a different Python: 3.15.0 not in '<3.13,>=3.9'

## Baseline

145 passed**, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
