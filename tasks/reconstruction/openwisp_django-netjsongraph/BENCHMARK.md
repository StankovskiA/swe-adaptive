# openwisp_django-netjsongraph

**Task:** reconstruction
**Repository:** https://github.com/openwisp/django-netjsongraph
**Commit:** `1f6f5a90dd82892d301c29e5bdcc05bcce4ffbcd`
**Licence:** MIT
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

ERROR: No matching distribution found for openwisp-utils~=0.5.0

## Baseline

82 passed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
