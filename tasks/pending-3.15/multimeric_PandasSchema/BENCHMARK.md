# multimeric_PandasSchema

**Task:** migration-or-reconstruction
**Repository:** https://github.com/multimeric/PandasSchema
**Commit:** `a38895ccd5b4e6d5c0279ca20389387128cdca4d`
**Licence:** 
**Baseline:** Python 3.10
**Target:** Python 3.15 (pending rebuild; current artefacts target 3.13)
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

FAILED test/test_validation.py::Dtype::test_invalid_items - TypeError: Cannot interpret '<U7' as a data type

## Baseline

66 passed, 1 deselected (pre-existing unrelated failure)

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
