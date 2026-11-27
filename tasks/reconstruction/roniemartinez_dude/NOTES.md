# Valid Case: roniemartinez/dude

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

unknown — check log output above for details

```
ImportError while loading conftest '/root/code/tests/conftest.py'.
tests/conftest.py:9: in <module>
    import respx
E   ModuleNotFoundError: No module named 'respx'
```

## Why 3.15 installation fails

```
#9 3.983 ERROR: Could not find a version that satisfies the requirement braveblock<0.6.0,>=0.5.0 (from pydude) (from versions: none)
#9 3.983 INFO: pip is looking at multiple versions of pydude to determine which version is compatible with other requirements. This could take a while.
#9 3.983 ERROR: No matching distribution found for braveblock<0.6.0,>=0.5.0
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -e .  && pip install pytest pytest-clarity pytest-cov" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -e .  && pip install pytest pytest-clarity pytest-cov:
3.336   Checking if build backend supports build_editable: finished with status 'done'
3.337   Getting requirements to build editable: started
3.418   Getting requirements to build editable: finished with status 'done'
3.419   Preparing editable metadata (pyproject.toml): started
3.569   Preparing editable metadata (pyproject.toml): finished with status 'done'
3.691 Collecting PyYAML<7.0,>=6.0 (from pydude==0.28.0)
3.691   Using cached pyyaml-6.0.3-cp315-cp315-linux_x86_64.whl
3.983 ERROR: Could not find a version that satisfies the requirement braveblock<0.6.0,>=0.5.0 (from pydude) (from versions: none)
3.983 INFO: pip is looking at multiple versions of pydude to determine which version is compatible with other requirements. This could take a while.
3.983 ERROR: No matching distribution found for braveblock<0.6.0,>=0.5.0
------
_Dockerfile_tmp_roniemartinez_dude_28496:5
--------------------
   4 |     COPY . .
```
