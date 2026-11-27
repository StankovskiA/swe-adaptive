# SpikeInterface_spikeextractors

**Task:** reconstruction
**Repository:** https://github.com/SpikeInterface/spikeextractors.git
**Commit:** `d24335cc2fa6e407469b790dc8fea2fdadb2b2a3`
**Licence:** MIT
**Baseline:** Python 3.11
**Target:** Python 3.15
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

E   FileNotFoundError: [Errno 2] No such file or directory: 'git'

## Baseline

14 passed**, 31 failed (data-dependent), 1 warning

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
