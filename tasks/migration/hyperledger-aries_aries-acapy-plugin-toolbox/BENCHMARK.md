# hyperledger-aries_aries-acapy-plugin-toolbox

**Task:** migration
**Repository:** https://github.com/hyperledger-aries/aries-acapy-plugin-toolbox
**Commit:** `9da91c7fbee8dd30aa5807adff984f9b4236174f`
**Licence:** Apache-2.0
**Baseline:** Python 3.7
**Target:** Python 3.15
**Oracle:** M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)

## Problem

ERROR: No matching distribution found for aries-cloudagent<0.8.0,>=0.7.4

## Baseline

48 passed, 0 failed

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
