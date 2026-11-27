# criteo_biggraphite

**Task:** reconstruction
**Repository:** https://github.com/criteo/biggraphite.git
**Commit:** `1f647ada6b3f2b2f3fb4e59d326f73a2c891fc30`
**Licence:** Apache-2.0
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_accessor.py'.

## Baseline

131 passed**, 54 skipped, 2 warnings

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
