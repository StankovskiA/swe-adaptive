# jkwill87_stonky

**Task:** reconstruction
**Repository:** https://github.com/jkwill87/stonky.git
**Commit:** `ec757097b1079b939f26b878ce48447fefcb7f53`
**Licence:** MIT
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_api.py'.

## Baseline

See NOTES.md

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
