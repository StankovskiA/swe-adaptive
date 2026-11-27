# YelpArchive_send_nsca

**Task:** reconstruction
**Repository:** https://github.com/YelpArchive/send_nsca.git
**Commit:** `8ad96b069c2bc200ca38dcc6fad0c7a8b3e47475`
**Licence:** GPL-2.0
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/integration/test_basic.py'.

## Baseline

15 passed**, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
