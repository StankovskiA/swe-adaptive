# Verification record

**Status:** complete
**Timestamp (UTC):** 2026-11-27T16:57:20Z
**Scope:** 114 tasks — 47 migration, 67 reconstruction
**Result:** 114 / 114 reproduced

## What was verified

For every task:

1. clone the upstream repository at the recorded 40-character commit;
2. build `Dockerfile.baseline`;
3. run it;
4. build `Dockerfile.target` (Python 3.15).

The expected outcome depends on the task:

| Task | Baseline | Target | Meaning |
|---|---|---|---|
| Migration (47) | builds **and passes** | build **fails** | verified failure pair |
| Reconstruction (67) | builds **and fails** as documented | build **fails** | verified starting state |

`ok` therefore means "the artifact behaves as the task definition says", not "the task has been
solved". No agent was run during verification.

## Environment

| Item | Value |
|---|---|
| Docker | 29.2.0, build 0b9d198, Linux containers |
| Host | Windows, Docker Desktop |
| CPUs available to Docker | 20 |
| Memory available to Docker | 16.5 GB |
| Network | GitHub and PyPI reachable |

Base images were pulled at verification time. The Dockerfiles use mutable tags
(`python:3.8-slim`, `python:3.10-slim`, `python:3.15-slim`), so this record is a **point-in-time**
check: the same files may build differently after a base-image update. Pinning image digests is the
next step if long-term bit-reproducibility is required.

## Results

| Task type | Tasks | `ok` | Other |
|---|---:|---:|---:|
| Migration | 47 | 47 | 0 |
| Reconstruction | 67 | 67 | 0 |
| **Total** | **114** | **114** | **0** |

Raw record: [`verification/reproduction_report.json`](verification/reproduction_report.json)
SHA-256: `ff66e5dc1d4311a9a6fcb14fe9e482b94920fda72d52612011126e3aed563666`

Machine-readable environment record: [`verification/environment.json`](verification/environment.json).

## Reclassifications made during verification

Eight tasks originally filed as reconstruction had a **passing baseline**, so they are failure
pairs, not reconstruction tasks; their 3.15 target fails. They were moved to `tasks/migration/`:

`erik_alexandra`, `fcakyon_pywhisper`, `gmr_tredis`, `iotaledger-archive_iota.py`,
`metachris_logzero`, `openwisp_django-netjsongraph`, `target_matrixprofile-ts`,
`YelpArchive_clusterman`.

## Excluded instances

Eleven constructed instances are not in the release:

- 8 already pass at Python 3.15 (`skip_passing`);
- 3 repositories are no longer publicly available: `microsoft/mysqltoolsservice`,
  `markhoerth/dremio_client`, `datafold/sqeleton`.

## What is not verified

- **Solvability of reconstruction.** The starting failure is verified for all 67; a known fix is
  recorded only for the ten recipes used in the study (R1/R2/R3). The other 57 are verified starting
  states, not verified solvable tasks.
- **Agent performance.** No agent runs are part of this record.
- **Scoring.** The scorer is released separately; this record covers task validity only.

## Reproduce this record

```bash
cd swe-adaptive
python construction/check_reproduction.py --mode static     # metadata and reachability
python construction/check_reproduction.py --mode build      # full rebuild (Docker required)
```

The build audit writes `construction/reproduction_report.json`. On Windows, use
`git -c core.longpaths=true` when cloning and keep `.git` in the checkout: some projects use
`setuptools-scm`.
