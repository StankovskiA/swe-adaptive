# openedx-unsupported_bok-choy

**Task:** reconstruction
**Repository:** https://github.com/openedx-unsupported/bok-choy.git
**Commit:** `8de7fd12ae290dce1b2638b4b470e80a90a88499`
**Licence:** Apache-2.0
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

error: subprocess-exited-with-error

## Baseline

19 passed**, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
