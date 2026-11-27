# koaning_whatlies

**Task:** reconstruction
**Repository:** https://github.com/koaning/whatlies.git
**Commit:** `b7672db9661bf68e9c46b5f06745e051a4f30c3c`
**Licence:** Apache-2.0
**Baseline:** Python 3.8
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_embeddingset.py'.

## Baseline

118 passed**, 324 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
