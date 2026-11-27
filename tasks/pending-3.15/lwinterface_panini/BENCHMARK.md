# lwinterface_panini

**Task:** migration-or-reconstruction
**Repository:** lwinterface/panini
**Commit:** `936fa3fdbdcfbf0be9cb8b73a00e2cff4234bc3c`
**Licence:** 
**Baseline:** Python 3.10
**Target:** Python 3.13
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

aiohttp/_websocket.c:198:12: fatal error: longintrepr.h: No such file or directory

## Baseline

not recorded

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
