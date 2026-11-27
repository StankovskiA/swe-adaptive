# rhasspy_gruut-ipa

**Task:** reconstruction
**Repository:** https://github.com/rhasspy/gruut-ipa.git
**Commit:** `ec9ae6ce7cca0103d9a563fcde3352f805a8e27e`
**Licence:** MIT
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_accent.py'.

## Baseline

28 passed**

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
