# litl_backoff

**Task:** migration-or-reconstruction
**Repository:** https://github.com/litl/backoff
**Commit:** `d82b23c42d7a7e2402903e71e7a7f03014a00076`
**Licence:** 
**Baseline:** Python 3.8
**Target:** Python 3.13
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

Error 1 — `asyncio.get_event_loop()` raises RuntimeError in Python 3.10+ when called outside a running loop

## Baseline

123 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
