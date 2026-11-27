# multimeric_PandasSchema

**Task:** migration
**Repository:** https://github.com/multimeric/PandasSchema
**Commit:** `a38895ccd5b4e6d5c0279ca20389387128cdca4d`
**Licence:** GPL-3.0
**Baseline:** Python 3.10
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

FAILED test/test_validation.py::Dtype::test_invalid_items - TypeError: Cannot interpret '<U7' as a data type

## Baseline

The baseline builds and its suite passes.

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
