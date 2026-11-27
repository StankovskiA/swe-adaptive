# natelandau_obsidian-metadata

**Task:** migration-or-reconstruction
**Repository:** https://github.com/natelandau/obsidian-metadata
**Commit:** `42083f3dc3f07d812c9cd499174f410ba83d057b`
**Licence:** 
**Baseline:** Python 
**Target:** Python 3.13
**Oracle:** R1 strict; R2 permissive; R3 environment-only

## Problem

`obsidian-metadata` is a CLI tool for managing Obsidian vault metadata. It pins `regex<2024.0.0,>=2023.8.8` as a core dependency. The `regex` package is a C extension providing adv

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
