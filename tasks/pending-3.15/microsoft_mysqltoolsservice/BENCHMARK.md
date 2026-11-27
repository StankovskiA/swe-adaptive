# microsoft_mysqltoolsservice

**Task:** migration-or-reconstruction
**Repository:** microsoft/mysqltoolsservice
**Commit:** ``
**Licence:** 
**Baseline:** Python 3.8
**Target:** Python 3.15 (pending rebuild; current artefacts target 3.13)
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

2. **TypeError: 'bool' object is not callable** — tests in `query/` and `scripting/` that

## Baseline

443 passed**, 149 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
