# roniemartinez_dude

**Task:** reconstruction
**Repository:** https://github.com/roniemartinez/dude.git
**Commit:** `85a5fddbe0b55df9e6d6d2376094b46e3fea54f4`
**Licence:** GPL-3.0
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while loading conftest '/root/code/tests/conftest.py'.

## Baseline

32 passed**, 0 failures

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
