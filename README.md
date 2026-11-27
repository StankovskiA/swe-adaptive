# SWE-Adaptive: A Benchmark Dataset for Agentic Adaptive Maintenance of Python Projects

[![Project Status: Active](https://www.repostatus.org/badges/latest/active.svg)](https://www.repostatus.org/#active)
[![DOI](https://img.shields.io/badge/DOI-pending-lightgrey.svg)](#citation)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## Overview

SWE-Adaptive is a repository-level benchmark for adaptive maintenance of Python projects. A task
starts from an archived project and asks for it to be brought to **Python 3.15**, the current latest
bugfix release.

- **116 instances**: **113 ready tasks** and 3 pending verification.
- **37 migration failure pairs** and **76 baseline-reconstruction tasks**.
- Historical baselines span Python 3.7--3.12; every target is Python 3.15.
- Each task ships a baseline Dockerfile, a 3.15 target Dockerfile, a benchmark card and per-task
  metadata.
- Constructed from 13,469 queried archived Python repositories; 9 constructed instances are excluded
  (8 already pass at 3.15 and 1 is no longer publicly available).
- Evaluation is patch-only: the agent never supplies the Dockerfile used to judge it.

## Two tasks

| Task | Starting state | Acceptance |
|---|---|---|
| **Migration** | The project installs and its suite passes on a historical interpreter, and fails under 3.15 | `M1` fail-to-pass tests pass; `M2` additionally every baseline-passing test still passes |
| **Reconstruction** | The project installs, but its own suite does not pass at the recorded interpreter | `R1` suite passes with tests byte-identical; `R2` permits declared test-API migrations; `R3` records environment-only repair and never promotes |

The migration arm is a **failure pair**: the baseline passes and the target fails. The
reconstruction arm is the case in which no verified passing baseline exists; restoring one is a task
in its own right, not preprocessing. The two tasks have different starting states and different
accepted units, so their figures are reported separately.

## Breaking change categories

Primary cause of the 3.15 failure for the 113 ready tasks. Categories are mutually exclusive at the
primary-cause level; an instance may involve several contributing causes.

| Category | Count | Share |
|---|---:|---:|
| C extension / binary build failure (`c_extension`) | 48 | 42% |
| Legacy setuptools or packaging patterns (`setuptools_legacy`) | 20 | 18% |
| Dependency API removed or changed (`dependency_api`) | 17 | 15% |
| Build backend or tooling failure (`build_tool`) | 10 | 9% |
| No binary wheel for Python 3.15 (`no_wheel`) | 7 | 6% |
| Packaging metadata incompatible with 3.15 (`packaging_metadata`) | 5 | 4% |
| Standard-library module removed (`stdlib_removed`) | 4 | 4% |
| Missing test dependency (`missing_test_dependency`) | 2 | 2% |
| **Total** | **113** | **100%** |

## Repository layout

```
tasks/
  index.json                    release index (113 tasks, schema 2.1)
  migration/<instance>/         Dockerfile.baseline
                                Dockerfile.target      # python:3.15
                                BENCHMARK.md
                                metadata.json
  reconstruction/<instance>/    same four files, oracle R1/R2/R3
  pending-3.15/<instance>/      3 instances awaiting a verified 3.15 build
schema/instances.schema.json    index schema
construction/                   construction pipeline and source metadata
harness/                        patch-only runner and immutable scorer   (pending)
docs/                           data card, scoring, positioning          (pending)
```

## Reproducing a task

```bash
git clone <repository> && cd <repository> && git checkout <commit>

# baseline: must build and pass
docker build -f tasks/<task>/<instance>/Dockerfile.baseline .
docker run --rm <image>

# target: must fail on the pristine tree
docker build -f tasks/<task>/<instance>/Dockerfile.target .
```

`metadata.json` records the baseline interpreter, the commit, the licence, the test command, the
failure category and the extracted failure message. `BENCHMARK.md` is the human-readable card.

## Evaluation protocol

An agent receives the repository at the recorded commit and returns a **patch**. Scoring is
performed outside the agent's control:

1. apply the patch to a clean checkout at the recorded commit;
2. restore the test tree from the benchmark copy;
3. build the benchmark's `Dockerfile.target` (Python 3.15);
4. run the suite and apply `M1`/`M2` for migration or `R1`/`R2` for reconstruction;
5. reject a patch that edits, skips or deletes tests.

The agent never writes the Dockerfile that decides acceptance, and cannot report its own success.
The immutable scorer is part of the v2 work; until it is added, `harness/` is empty and the
reproduction commands above are the reference procedure.

## Data and provenance

- Construction pipeline: `construction/` (scraper, automated pipeline, manual-review records).
- Per-task environment: baseline interpreter and commit in `metadata.json`; the source index is
  `construction/instances_v2.json`.
- Licences are recorded per task and were read from each upstream repository's `LICENSE` file.
- The dataset is released under MIT; each benchmarked repository keeps its own licence.

## Known limitations

- 3 instances are pending verification at 3.15 and are excluded from the ready counts.
- The immutable scorer is not yet implemented (see Evaluation protocol).

## Citation

Citation metadata is in `CITATION.cff`. **DOI: pending** (Zenodo deposit at release).

## Licence

MIT (see `LICENSE`). Each benchmarked repository retains its own licence.
