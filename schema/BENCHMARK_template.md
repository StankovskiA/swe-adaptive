# Benchmark: {repo_name}

<!-- Fixed template (v2). Human-readable companion to instances.json.
     Fill every field; do not add or rename headings, so instances stay comparable. -->

**Repository:** {repo_url}
**Commit:** {commit}
**License:** {license}
**Language:** {language}
**Test framework:** {test_framework}

---

## Environment

| | Baseline (from_env) | Target (to_env) |
|---|---|---|
| Python | {from_python} | {to_python} |
| Dependency resolution | {from_resolution} | {to_resolution} |

**Base image (digest):** `{base_image_digest}`
**Manifests:** {manifests}
**Test command:** `{test_command}`

## Ground truth

| | |
|---|---|
| Failure pair (baseline passes, target fails) | {fp} |
| Verified solvable (independent forward fix) | {vs} |
| Verification evidence | {vs_evidence} |

## Failure taxonomy

**Primary category:** {primary_category}
**All contributing failure modes:** {failure_modes}
**Number of interacting failure modes:** {n_interactions}

## Complexity instrument (a-priori)

| D1 version distance | D2 breaking-API surface | D3 fan-out | D4 pattern | D5 edit exposure | D6 feedback | D7 ecosystem |
|---|---|---|---|---|---|---|
| {D1} | {D2} | {D3} | {D4} | {D5} | {D6} | {D7} |

## Reproduction

```bash
# baseline (expected: pass)
docker build -f Dockerfile.test .

# target (expected: fail)
docker build -f Dockerfile.target .

# grading (benchmark-owned, never shown to the agent)
docker build -f Dockerfile.grade .
```

## Errors at target

```
{target_error_output}
```

## Interventions (environment reconstruction)

{interventions}

## Provenance

{provenance}
