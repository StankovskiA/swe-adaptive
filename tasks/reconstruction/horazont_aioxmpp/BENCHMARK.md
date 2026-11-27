# horazont_aioxmpp

**Task:** reconstruction
**Repository:** https://github.com/horazont/aioxmpp.git
**Commit:** `c17303c1df82ef0940e60fc2f5fffbf613d6a542`
**Licence:** GPL-3.0
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

tests/test_errors.py::TestUserValueError::test_is_value_and_user_error PASSED [  4%]

## Baseline

4549 passed**, 3 failed, 65 skipped

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
