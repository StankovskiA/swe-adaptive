# Usage

How to use the benchmark: build a task, run an agent, and evaluate the result.

## Requirements

- Docker with Linux containers (verified with Docker 29.2)
- `git`
- ~25 GB free disk for a full pass; ~16 GB memory recommended
- Network access to GitHub and PyPI
- Python 3.10+ only for the helper scripts, not for the tasks

## Tasks

Each task lives in `tasks/<task-type>/<instance>/`:

| File | Content |
|---|---|
| `Dockerfile.baseline` | historical environment, pinned by commit and dependency resolution |
| `Dockerfile.target` | Python 3.15 environment |
| `BENCHMARK.md` | human-readable card: repository, commit, baseline, problem, oracle |
| `metadata.json` | machine-readable: commit, licence, interpreter, tests, failure modes, problem text |
| `NOTES.md` | reconstruction only: why the baseline suite fails, and what was repaired |

The release index is `tasks/index.json`: 114 tasks (47 migration, 67 reconstruction), schema 2.1.

## Building a task

The build context is the **repository checkout at the recorded commit**, not the task directory.

```bash
BENCH=/path/to/swe-adaptive
ID=comtravo_ctparse
TYPE=migration

git clone <repo_url> repo && cd repo
git -c core.longpaths=true checkout <commit>     # Windows: long paths matter

# baseline: must build and pass for migration
docker build -f "$BENCH/tasks/$TYPE/$ID/Dockerfile.baseline" -t "$ID:base" .
docker run --rm "$ID:base"

# target: must fail on the pristine tree
docker build -f "$BENCH/tasks/$TYPE/$ID/Dockerfile.target" -t "$ID:target" .
```

Expected outcomes:

| Task type | Baseline run | Target build |
|---|---|---|
| Migration | exit 0 (suite passes) | non-zero (fails) |
| Reconstruction | non-zero (suite fails as documented) | non-zero (fails) |

Keep `.git` in the checkout. Some projects derive their version with `setuptools-scm` and cannot
install without it.

## Running an agent

The agent receives the repository at the recorded commit and the task card, and returns a **patch**.
The benchmark does not ship an agent runner.

Rules the evaluation assumes:

- the agent may edit project source, dependency declarations and build configuration;
- the agent **must not** edit, delete, skip or deselect tests, test data, `conftest.py`, or the
  benchmark's Dockerfiles;
- the agent does not supply the Dockerfile used for grading.

## Oracles

Acceptance is declared per task and is not part of the measurement.

**Migration**

- `M1`: all fail-to-pass tests pass.
- `M2`: `M1` plus every baseline-passing test still passes.

**Reconstruction**

- `R1`: the suite passes with test paths byte-identical to the recorded commit.
- `R2`: as `R1`, permitting declared, semantics-preserving test-API migrations.
- `R3`: environment-only repair; diagnostic, never promotes.

## Evaluating a patch

Scoring is released separately from this benchmark. The procedure it must implement:

1. apply the patch to a clean checkout at the recorded commit;
2. restore the test tree from the benchmark copy;
3. build the benchmark's `Dockerfile.target`;
4. run the suite and apply `M1`/`M2` or `R1`/`R2`;
5. reject a patch that changes tests or test configuration in a way that alters collection.

Report `resolved` only if the declared oracle passes.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `Filename too long` on clone | Windows path limit | `git -c core.longpaths=true clone ...` |
| `setuptools-scm was unable to detect version` | `.git` excluded from the build context | keep `.git` in the checkout |
| Baseline builds but tests fail on migration | dependency drift or missing service | check `BENCHMARK.md`; pin versions or provide the service |
| Target passes | base-image or dependency drift | record the date; the task may need retargeting |
| `No space left on device` | Docker build cache | `docker builder prune -f` |
| Build killed | memory limit | raise Docker Desktop memory or reduce parallelism |

Base images are mutable tags (`python:3.8-slim`, `python:3.15-slim`). Verification is therefore a
point-in-time record; see `VERIFICATION.md`.

## Citation and licence

Citation metadata is in `CITATION.cff`. The dataset is MIT; each benchmarked repository keeps its own
licence, recorded in `metadata.json`.
