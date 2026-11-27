# DarkCat09_python-aternos

**Task:** reconstruction
**Repository:** https://github.com/DarkCat09/python-aternos
**Commit:** `04ba96108e723b2ef2229255d3be9ea99af1a412`
**Licence:** Apache-2.0
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_http.py'.

## Baseline

7 passed, 4 skipped

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
