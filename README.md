# SWE-Adaptive: A Benchmark Dataset for Agentic Adaptive Maintenance of Python Projects

[![Project Status: Active](https://www.repostatus.org/badges/latest/active.svg)](https://www.repostatus.org/#active)
[![DOI](https://img.shields.io/badge/DOI-pending-lightgrey.svg)](#citation)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Status:** v2.0.0 (2026-11-27). **114/114 tasks reproduced** — see [VERIFICATION.md](VERIFICATION.md). Usage: [USAGE.md](USAGE.md).

## Overview

SWE-Adaptive is a repository-level benchmark for adaptive maintenance of Python projects. A task
starts from an archived project and asks for it to be brought to **Python 3.15**, the current latest
bugfix release.

- **114 tasks**: **47 migration failure pairs** (baseline passes, 3.15 target fails) and
  **67 reconstruction tasks** (starting suite fails, 3.15 target fails).
- Reconstruction starting states are verified for all 67; solvability is demonstrated for the ten
  recipes used in the study (R1/R2), not for all.
- Historical baselines span Python 3.7--3.12; every target is Python 3.15.
- Each task ships a baseline Dockerfile, a 3.15 target Dockerfile, a benchmark card and per-task
  metadata.
- Constructed from 13,469 queried archived Python repositories.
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

Primary cause of the 3.15 failure for the 114 tasks. Categories are mutually exclusive at the
primary-cause level; an instance may involve several contributing causes. Percentages are rounded.

| Category | Count | Share |
|---|---:|---:|
| C extension / binary build failure (`c_extension`) | 47 | 41% |
| Legacy setuptools or packaging patterns (`setuptools_legacy`) | 19 | 17% |
| Dependency API removed or changed (`dependency_api`) | 17 | 15% |
| Build backend or tooling failure (`build_tool`) | 12 | 10% |
| No binary wheel for Python 3.15 (`no_wheel`) | 7 | 6% |
| Packaging metadata incompatible with 3.15 (`packaging_metadata`) | 5 | 4% |
| Standard-library module removed (`stdlib_removed`) | 4 | 4% |
| Missing test dependency (`missing_test_dependency`) | 3 | 3% |
| **Total** | **114** | **100%** |

## Repository layout

```
tasks/
  index.json                    release index (114 tasks, schema 2.1)
  migration/<instance>/         Dockerfile.baseline
                                Dockerfile.target      # python:3.15
                                BENCHMARK.md
                                metadata.json
  reconstruction/<instance>/    same four files, oracle R1/R2/R3
schema/instances.schema.json    index schema
construction/                   construction pipeline and source metadata
docs/                           data card, scoring, positioning          (pending)
```

## Reproducing a task

The build context is the repository checkout at the recorded commit, not the task directory.
Keep `.git` in the checkout: some projects use `setuptools-scm` and cannot build without it.

```bash
BENCH=/path/to/swe-adaptive
git clone <repository> repo && cd repo && git checkout <commit>

# baseline: must build and pass
docker build -f "$BENCH/tasks/migration/<instance>/Dockerfile.baseline" -t <instance>:base .
docker run --rm <instance>:base

# target: must fail on the pristine tree
docker build -f "$BENCH/tasks/migration/<instance>/Dockerfile.target" -t <instance>:target .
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
The scoring implementation is distributed in the companion evaluation repository; this benchmark
defines the tasks, their Dockerfiles and their oracles.

## Data and provenance

- Construction pipeline: `construction/` (scraper, automated pipeline, manual-review records).
- Per-task environment: baseline interpreter and commit in `metadata.json`; the source index is
  `construction/instances_v2.json`.
- Licences are recorded per task and were read from each upstream repository's `LICENSE` file.
- The dataset is released under MIT; each benchmarked repository keeps its own licence.

## Citation

Citation metadata is in `CITATION.cff`. **DOI: pending** (Zenodo deposit at release).

## Licence

MIT (see `LICENSE`). Each benchmarked repository retains its own licence.
