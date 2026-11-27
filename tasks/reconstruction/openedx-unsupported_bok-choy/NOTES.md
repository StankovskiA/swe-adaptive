# Valid Case: openedx-unsupported/bok-choy

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

unknown — check log output above for details

```
TIMEOUT
```

## Why 3.15 installation fails

```
#9 9.365   error: subprocess-exited-with-error
#9 9.365   
#9 9.365   × Getting requirements to build wheel did not run successfully.
#9 9.365   │ exit code: 1
#9 9.365   ╰─> [78 lines of output]
#9 9.365       /tmp/pip-build-env-ppm_v4ko/overlay/lib/python3.15/site-packages/wheel/bdist_wheel.py:4: FutureWarning: The 'wheel' package is no longer the canonical location of the 'bdist_wheel' command, and will be removed in a future release. Please update to setuptools v70.1 or later which contains an integrated version of this command.
#9 9.365         warn(
#9 9.365       /tmp/pip-build-env-ppm_v4ko/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 9.365       !!
#9 9.365       
#9 9.365               ********************************************************************************
#9 9.365               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 9.365       
#9 9.365               License :: OSI Approved :: MIT License
#9 9.365       
#9 9.365               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 9.365               ********************************************************************************
#9 9.365       
#9 9.365       !!
#9 9.365         self._finalize_license_expression()
```
