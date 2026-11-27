# Valid Case: openwisp/django-netjsongraph

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
----------------------------------------------------------------------
Ran 0 tests in 0.000s

OK
```

## Why 3.15 installation fails

```
#9 3.331 ERROR: Could not find a version that satisfies the requirement openwisp-utils~=0.5.0 (from versions: 0.1.0a0, 0.1.0, 0.1.1, 0.1.2, 0.2, 0.2.1, 0.2.2, 0.3, 0.3.1, 0.3.2, 0.4, 0.4.1, 0.4.2, 0.4.3, 0.4.4, 0.4.5, 0.5, 0.5.1, 0.6, 0.6.1, 0.6.2, 0.6.3, 0.7, 0.7.1, 0.7.2, 0.7.3, 0.7.4, 0.7.5, 1.0, 1.0.1, 1.0.2, 1.0.3, 1.0.4, 1.0.5, 1.1, 1.1.1, 1.1.2, 1.2, 1.2.1, 1.2.2, 1.3, 1.3.1)
#9 3.331 ERROR: No matching distribution found for openwisp-utils~=0.5.0
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -r requirements.txt -r requirements-test.txt  && pip install -e .  && pip install pytest" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -r requirements.txt -r requirements-test.txt  && pip install -e .  && pip install pytest:
3.185                   ~~~~~~~~^
3.185 Please use pip<24.1 if you need to use this version.
3.321   Downloading openwisp_utils-0.5-py2.py3-none-any.whl.metadata (20 kB)
3.330 WARNING: Ignoring version 0.5 of openwisp-utils since it has invalid metadata:
3.330 Requested openwisp-utils~=0.5.0 from https://files.pythonhosted.org/packages/06/8e/a2a8904c3446381170d957efa2a482c6dcec54a907f3e1c54c3458e72fe8/openwisp_utils-0.5-py2.py3-none-any.whl (from -r requirements.txt (line 5)) has invalid metadata: Expected matching RIGHT_PARENTHESIS for LEFT_PARENTHESIS, after version specifier
3.330     django-filter (>=2.2.0<2.3.0) ; extra == 'rest'
3.330                   ~~~~~~~~^
3.330 Please use pip<24.1 if you need to use this version.
3.331 ERROR: Could not find a version that satisfies the requirement openwisp-utils~=0.5.0 (from versions: 0.1.0a0, 0.1.0, 0.1.1, 0.1.2, 0.2, 0.2.1, 0.2.2, 0.3, 0.3.1, 0.3.2, 0.4, 0.4.1, 0.4.2, 0.4.3, 0.4.4, 0.4.5, 0.5, 0.5.1, 0.6, 0.6.1, 0.6.2, 0.6.3, 0.7, 0.7.1, 0.7.2, 0.7.3, 0.7.4, 0.7.5, 1.0, 1.0.1, 1.0.2, 1.0.3, 1.0.4, 1.0.5, 1.1, 1.1.1, 1.1.2, 1.2, 1.2.1, 1.2.2, 1.3, 1.3.1)
3.331 ERROR: No matching distribution found for openwisp-utils~=0.5.0
------
_Dockerfile_tmp_openwisp_django-netjsongraph_28496:5
--------------------
   4 |     COPY . .
   5 | >>> RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip \
```
