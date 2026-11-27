# sassoftware_epdb

**Task:** migration-or-reconstruction
**Repository:** https://github.com/sassoftware/epdb
**Commit:** `903fc31cd5944d6f7c5ca57ea2aef5367c51309d`
**Licence:** 
**Baseline:** Python 3.10
**Target:** Python 3.13
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/test/test_client.py'.

## Baseline

15 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
