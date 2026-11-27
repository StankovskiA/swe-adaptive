# amazon-archives_aws-serverlessrepo-python

**Task:** reconstruction
**Repository:** https://github.com/amazon-archives/aws-serverlessrepo-python.git
**Commit:** `b08cb944d93519e05087fa51993a778623b69ec0`
**Licence:** Apache-2.0
**Baseline:** Python 3.9
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/unit/test_permission_helper.py'.

## Baseline

63 passed**, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
