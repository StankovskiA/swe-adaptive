# alisaifee_jira-cli

**Task:** reconstruction
**Repository:** https://github.com/alisaifee/jira-cli.git
**Commit:** `1287f860f58a58d4aec69f8b02c55545258d9f25`
**Licence:** MIT
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

E   AttributeError: module 'urllib3.connectionpool' has no attribute 'VerifiedHTTPSConnection'

## Baseline

13 passed**, 3 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
