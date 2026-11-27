# cuducos_calculadora-do-cidadao

**Task:** reconstruction
**Repository:** https://github.com/cuducos/calculadora-do-cidadao.git
**Commit:** `dbd15353c1b45159fbf9c80b10e58736e69a1b01`
**Licence:** GPL-3.0
**Baseline:** Python 3.12
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ImportError while importing test module '/root/code/tests/test_adapters.py'.

## Baseline

126 passed**, 0 failed, 1 warning

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
