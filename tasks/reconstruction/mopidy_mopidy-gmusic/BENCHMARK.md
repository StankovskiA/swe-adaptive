# mopidy_mopidy-gmusic

**Task:** reconstruction
**Repository:** https://github.com/mopidy/mopidy-gmusic
**Commit:** `7d3df06e0d3be21a8581e26c2144c44db62084dd`
**Licence:** Apache-2.0
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_extension.py'.

## Baseline

78 passed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
